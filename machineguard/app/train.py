import argparse
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import average_precision_score, precision_recall_curve, classification_report
import numpy as np
from .contract import FEATURES
from .artifact import digest, runtime

SOURCE = ["Type","Air temperature [K]","Process temperature [K]",
          "Rotational speed [rpm]","Torque [Nm]","Tool wear [min]"]

def train(csv, output, seed=42):
    df = pd.read_csv(csv)
    X = df[SOURCE].rename(columns=dict(zip(SOURCE,FEATURES)))
    y = df["Machine failure"]
    if X.isna().any().any() or not np.isfinite(X[FEATURES[1:]].to_numpy()).all() or not set(y.unique()) == {0,1}:
        raise ValueError("invalid dataset")
    if not set(X["product_type"]).issubset({"L","M","H"}):
        raise ValueError("unknown product type")
    X_train, X_hold, y_train, y_hold = train_test_split(X,y,test_size=.4,stratify=y,random_state=seed)
    X_val,X_test,y_val,y_test=train_test_split(X_hold,y_hold,test_size=.5,stratify=y_hold,random_state=seed)
    preprocess=ColumnTransformer([("type",OneHotEncoder(handle_unknown="error"),[FEATURES[0]])],remainder="passthrough")
    model=make_pipeline(preprocess,RandomForestClassifier(n_estimators=100,class_weight="balanced",random_state=seed,n_jobs=1))
    model.fit(X_train,y_train)
    scores=model.predict_proba(X_val)[:,1]
    p,r,t=precision_recall_curve(y_val,scores)
    f=2*p[:-1]*r[:-1]/np.maximum(p[:-1]+r[:-1],1e-12)
    threshold=float(t[int(np.argmax(f))])
    test_scores=model.predict_proba(X_test)[:,1]
    output=Path(output)
    output.mkdir(parents=True,exist_ok=False)
    joblib.dump(model,output/"model.joblib",compress=3)
    m={"model_version":output.name,"features":FEATURES,"threshold":threshold,
       "sha256":digest(output/"model.joblib"),"runtime":runtime(),"dataset_sha256":digest(csv),
       "seed":seed,"validation_ap":float(average_precision_score(y_val,scores)),
       "test_ap":float(average_precision_score(y_test,test_scores)),
       "test_report":classification_report(y_test,test_scores>=threshold,output_dict=True,zero_division=0)}
    (output/"manifest.json").write_text(json.dumps(m,indent=2))
    print(json.dumps(m,indent=2))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--csv",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    train(a.csv,a.output)
