"""Sentence embeddings with all-MiniLM-L6-v2 (ONNX). Long texts are split into chunks of at most 180 words and the
chunk vectors averaged, so no text is silently cut at the model's 256-token limit."""
import os
import numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
M = os.environ.get('MINILM_ONNX_DIR', 'model') + '/'   # folder holding model.onnx and tokenizer.json of all-MiniLM-L6-v2
_tok = Tokenizer.from_file(M + 'tokenizer.json'); _tok.enable_truncation(256); _tok.enable_padding()
_so = ort.SessionOptions(); _so.intra_op_num_threads = 2
_sess = ort.InferenceSession(M + 'model.onnx', _so, providers=['CPUExecutionProvider'])
_names = [i.name for i in _sess.get_inputs()]

def _encode(texts, bs=64):
    out = []
    order = np.argsort([len(t) for t in texts])
    for i in range(0, len(texts), bs):
        idx = order[i:i + bs]; enc = _tok.encode_batch([texts[j] for j in idx])
        ids = np.array([e.ids for e in enc], dtype=np.int64); mask = np.array([e.attention_mask for e in enc], dtype=np.int64)
        feed = {'input_ids': ids, 'attention_mask': mask}
        if 'token_type_ids' in _names: feed['token_type_ids'] = np.zeros_like(ids)
        h = _sess.run(None, feed)[0]; m = mask[..., None].astype(np.float32)
        v = (h * m).sum(1) / np.clip(m.sum(1), 1e-9, None)
        out.append((idx, v))
    res = np.zeros((len(texts), out[0][1].shape[1]), dtype=np.float32)
    for idx, v in out: res[idx] = v
    return res

def embed(texts, chunk_words=180):
    chunks, owner = [], []
    for i, t in enumerate(texts):
        w = t.split() or ['']
        for j in range(0, len(w), chunk_words):
            chunks.append(' '.join(w[j:j + chunk_words])); owner.append(i)
    v = _encode(chunks); owner = np.array(owner)
    res = np.zeros((len(texts), v.shape[1]), dtype=np.float32); np.add.at(res, owner, v)
    cnt = np.bincount(owner, minlength=len(texts))[:, None]; res /= np.clip(cnt, 1, None)
    return res / np.clip(np.linalg.norm(res, axis=1, keepdims=True), 1e-9, None)
