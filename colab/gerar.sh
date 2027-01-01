#!/bin/bash
# Gera, confere e refaz as falas ruins das aulas pedidas. Uso: bash gerar.sh 1   ou   bash gerar.sh 1-10
cd /content/espanhol
export PYTHONUNBUFFERED=1
PY=../venv/bin/python
# Falas geradas de cada vez, conforme a memória da placa. Na T4, em float32, o lote de 4 foi medido
# (pico de 11,8 GB); os outros são estimativa. Se faltar memória, o gerador divide o lote.
MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
if   [ "$MEM" -ge 38000 ]; then LOTE=16
elif [ "$MEM" -ge 21000 ]; then LOTE=8
elif [ "$MEM" -ge 14000 ]; then LOTE=4
else LOTE=2; fi
echo "placa com $MEM MB: lote $LOTE"
roda() { $PY tools/audio.py "$@" 2>&1 | grep --line-buffered -v "flash\|SoX\|sox\|sourceforge\|path variables\|^\*\|^ *$\|TensorFlow\|absl\|cpu_feature\|AVX\|pad_token"; }
echo "=== gerar $(date -u +%H:%M:%S)";              roda gerar "$@" --lote $LOTE
echo "=== conferir $(date -u +%H:%M:%S)";           roda conferir "$@" --descartar --lote $LOTE
echo "=== refazer descartadas $(date -u +%H:%M:%S)"; roda gerar "$@" --lote $LOTE
echo "=== conferir de novo $(date -u +%H:%M:%S)";   roda conferir "$@" --lote $LOTE
echo "=== fim $(date -u +%H:%M:%S)"
