#!/usr/bin/env python3
"""Dataset census for Paper 057 (OlympiadBench, arXiv:2402.14008v2).
The artifact census: the released dataset (Hugging Face
Hothan/OlympiadBench, 18 parquet configs + README, held entire
in p057/data/) counted row by row with pyarrow. This is hand
work outside the moat-prep harness's closed shapes — no shape
covers parquet — and is named as a fallback at 75.1.3, on the
precedent of Paper 051's executed strings. Output:
dataset_census.txt. Run with p057/venv's python (pyarrow)."""
import pyarrow.parquet as pq
import pyarrow as pa
import glob, collections, json, sys

files = sorted(glob.glob('data/*.parquet'))
per_file = {}
tables = []
for f in files:
    t = pq.read_table(f)
    per_file[f.split('/')[-1]] = t.num_rows
    tables.append(t)
t = pa.concat_tables(tables)
d = t.to_pylist()
out = []
def emit(s=""):
    out.append(s); print(s)

emit(f"files: {len(files)} parquet configs")
for k, v in per_file.items():
    emit(f"  {k}: {v}")
emit(f"total rows: {len(d)}")
def cnt(field):
    return dict(collections.Counter(r[field] for r in d).most_common())
emit(f"subject: {cnt('subject')}")
emit(f"language: {cnt('language')}")
emit(f"difficulty: {cnt('difficulty')}")
emit(f"question_type: {cnt('question_type')}")
emit(f"modality: {cnt('modality')}")
emit(f"answer_type: {cnt('answer_type')}")
img = [r for r in d if r['image_1'] is not None]
emit(f"rows with image_1: {len(img)} (Math {sum(1 for r in img if r['subject']=='Math')}, Physics {sum(1 for r in img if r['subject']=='Physics')})")
emit(f"rows without solution: {sum(1 for r in d if not r['solution'])}")
noans = [r for r in d if not r['final_answer']]
emit(f"rows without final_answer: {len(noans)} (by type: {dict(collections.Counter(r['question_type'] for r in noans))})")
emit(f"theorem-proof rows WITH final_answer: {sum(1 for r in d if r['question_type']=='Theorem proof' and r['final_answer'])}")
emit(f"open-ended rows without final_answer: {sum(1 for r in d if r['question_type']=='Open-ended' and not r['final_answer'])}")
emit(f"is_multiple_answer true: {sum(1 for r in d if r['is_multiple_answer'])}")
emit(f"rows with context: {sum(1 for r in d if r['context'])}")
emit(f"rows with explicit tolerance (error field): {sum(1 for r in d if r['error'])}")
emit(f"rows with unit: {sum(1 for r in d if r['unit'])}")
emit(f"distinct ids: {len(set(r['id'] for r in d))}; id range {min(r['id'] for r in d)}-{max(r['id'] for r in d)}")
emit("subfield:")
for k, v in collections.Counter(r['subfield'] for r in d).most_common():
    emit(f"  {k}: {v}")
pe = [r for r in d if r['subject'] == 'Physics' and r['language'] == 'English']
emit(f"physics EN rows: {len(pe)}; with context {sum(1 for r in pe if r['context'])}; distinct contexts {len(set(r['context'] for r in pe if r['context']))}")
json.dump(per_file, open('per_file_counts.json', 'w'), indent=1)
open('dataset_census.txt', 'w', encoding='utf-8').write("\n".join(out) + "\n")
