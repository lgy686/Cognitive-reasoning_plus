"""轻量概率模型，归一化、转移次数及回归参数仅在训练组拟合。"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .dataset import PROB, STATE


def features(frame, variant: str):
    cols = [frame[PROB].to_numpy()]
    if variant not in {"full","no_history","no_state"}:
        raise ValueError("Unknown feature variant")
    if variant != "no_history":
        cols.extend([np.eye(6)[frame.previous.to_numpy()+1], np.log1p(frame[["duration_s"]])])
    if variant != "no_state" and STATE[0] in frame:
        cols.append(frame[STATE].to_numpy())
    return np.column_stack(cols)


def fit(frame, cfg):
    train, val = frame.role.eq("train"), frame.role.eq("validation")
    current = frame[PROB].to_numpy()
    counts = np.ones((5,5))
    np.add.at(counts, (current[train].argmax(axis=1), frame.target[train]), 1)
    transition = counts / counts.sum(axis=1, keepdims=True)
    x = features(frame,cfg["variant"])
    best_loss, best = np.inf, None
    history = []
    for strength in cfg["regularization_C"]:
        model = make_pipeline(StandardScaler(), LogisticRegression(C=strength, max_iter=2000, random_state=cfg["seed"]))
        model.fit(x[train], frame.target[train])
        p = np.zeros((int(val.sum()),5))
        p[:,model.classes_] = model.predict_proba(x[val])
        loss = log_loss(frame.target[val],p,labels=np.arange(5))
        history.append(dict(C=strength,validation_log_loss=float(loss)))
        if loss < best_loss:
            best_loss, best = loss, model
    if best is None:
        raise ValueError("Empty regularization grid")
    prob = np.zeros_like(current)
    prob[:,best.classes_] = best.predict_proba(x)
    return {"persistence":current,"transition":current @ transition,"logistic":prob}, best, transition, history
