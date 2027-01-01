#!/bin/bash
# Prepara uma máquina nova do Colab (com GPU) para gerar o áudio. Pode rodar de novo.
set -euo pipefail
cd /content
[ -d espanhol ] || git clone -q https://github.com/marceloasl99/espanhol-aulas-para-it.git espanhol
git -C espanhol pull -q --ff-only || echo "aviso: não atualizei o projeto (há arquivos alterados na máquina)"
# Ambiente à parte, que aproveita o PyTorch com CUDA que o Colab já traz.
# --without-pip: o Colab não traz o ensurepip; o pip do sistema é enxergado pelo ambiente.
[ -x venv/bin/python ] && venv/bin/python -m pip --version >/dev/null 2>&1 || python -m venv --clear --without-pip --system-site-packages venv
venv/bin/python -m pip install -q -r espanhol/tools/requirements-audio.txt
venv/bin/python -c "
import torch, transformers, qwen_tts
print('torch', torch.__version__, '| transformers', transformers.__version__, '| GPU', torch.cuda.get_device_name(0))
"
cd espanhol && ../venv/bin/python tools/audio.py ambiente
