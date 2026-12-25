"""Run in Colab after mounting Drive. Copy original evidence without touching trained weights."""
from pathlib import Path
from datetime import datetime
import shutil, hashlib, json
import pandas as pd
import yaml
runs=Path('/content/drive/MyDrive/Data_ai_1/runs')
dest=Path('/content/drive/MyDrive/Data_ai_1')/('d3_originals_'+datetime.now().strftime('%Y%m%d_%H%M%S'))
dest.mkdir(exist_ok=False)
folders={'MT_ATFL_seed12':1,'MT_ATFL_seed2':2,'MT_ATFL_seed3':3,'FA_DML_seed13':1,'FA_DML_seed2':2,'FA_DML_seed3':3}
for folder,seed in folders.items():
    src=runs/folder; dst=dest/folder;dst.mkdir()
    args=yaml.safe_load((src/'args.yaml').read_text()); history=pd.read_csv(src/'results.csv')
    assert args['seed']==seed and args['epochs']==100 and args['batch']==16 and len(history)==100, folder
    for pattern in ['*.csv','*.yaml','*.txt','*.log','*.png','*.jpg']:
        for file in src.glob(pattern):
            if file.is_file():shutil.copy2(file,dst/file.name)
    weights=src/'weights/best.pt'
    assert weights.exists(),weights
    (dst/'best_pt_sha256.txt').write_text(hashlib.sha256(weights.read_bytes()).hexdigest()+'\n')
for pattern in ['MT_ATFL_final_results_*.csv','FA_DML_final*.csv']:
    for file in runs.glob(pattern):shutil.copy2(file,dest/file.name)
for pattern in ['MT_ATFL_eval_seed*','FA_DML_eval_seed*']:
    for folder in runs.glob(pattern):
        if folder.is_dir():shutil.copytree(folder,dest/folder.name)
config=Path('/content/auvd.yaml')
if config.exists():shutil.copy2(config,dest/config.name)
root=Path('/content/data')
if root.exists():
    lines=[]
    for file in sorted(root.rglob('*')):
        if file.is_file() and file.suffix.lower() in {'.jpg','.jpeg','.png','.bmp','.txt','.tif','.tiff'}:
            lines.append(hashlib.sha256(file.read_bytes()).hexdigest()+'  '+str(file.relative_to(root)))
    (dest/'dataset_sha256.txt').write_text('\n'.join(lines)+'\n')
print('Exported original run evidence to',dest)
