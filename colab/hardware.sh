#!/bin/bash
# Fotografa a máquina do Colab: placa, processador, memória, disco e versões.
echo "data (UTC): $(date -u '+%Y-%m-%d %H:%M:%S')"
echo "--- placa";        nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
/content/venv/bin/python -c "
import torch; p = torch.cuda.get_device_properties(0)
print('capacidade CUDA', torch.cuda.get_device_capability(0), '| CUDA do torch', torch.version.cuda, '| memória utilizável GB', round(p.total_memory/2**30, 1))" 2>/dev/null
echo "--- processador";  lscpu | grep -E "Model name|^CPU\(s\)|Thread|Core"
echo "--- memória";      free -h
echo "--- disco";        df -h /content | tail -1
echo "--- sistema";      . /etc/os-release; echo "$PRETTY_NAME"; uname -r
echo "--- programas";    /content/venv/bin/python --version; ffmpeg -version | head -1
/content/venv/bin/python -m pip list 2>/dev/null | grep -iE "^(torch|torchaudio|transformers|qwen-tts|accelerate|numpy|soundfile) "
