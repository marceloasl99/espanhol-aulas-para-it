#!/bin/bash
# Gera as aulas pedidas, uma atrás da outra. Cada aula pronta e conferida ganha uma marca em
# <pasta de marcas>, e o notebook a baixa enquanto a próxima é gerada.
# Uso: bash fila.sh <hora limite em segundos desde 1970, ou 0> <pasta de marcas> <aulas...>
prazo=$1; marcas=$2; shift 2
mkdir -p "$marcas"
cada=600          # estimativa da primeira aula, em segundos; depois vale o tempo medido
for n in "$@"; do
  if [ "$prazo" -gt 0 ] && [ $(( $(date +%s) + cada )) -gt "$prazo" ]; then
    echo "=== parando: a próxima aula passaria da hora limite"; break
  fi
  inicio=$(date +%s)
  echo "=== aula $n"
  bash /content/gerar.sh "$n"
  nome=$(printf 'aula-%03d' "$n")
  mp3=/content/espanhol/audios/modulo-$(printf '%02d' $(( (n - 1) / 10 + 1 )))/$nome.mp3
  if [ -f "$mp3" ]; then touch "$marcas/$nome"; echo "=== pronta $nome"; else echo "=== falhou $nome"; fi
  cada=$(( $(date +%s) - inicio + 30 ))
done
echo "=== fila terminada"
