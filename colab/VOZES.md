# Vozes, idiomas e modelos usados

Ficha para gerar áudios **iguais** aos já feitos. Vozes aprovadas pelo ouvido em
01/01/2027.

## Os personagens

| Personagem | Idioma | Motor e modelo | De onde vem a voz |
| :--- | :--- | :--- | :--- |
| Dora, a narradora | Português do Brasil | Kokoro 1.0 (`kokoro-onnx` 0.4.9, arquivo `kokoro-v1.0.onnx`) | Voz pronta `pf_dora`, idioma `pt-br`, velocidade 1,0 |
| Lucía | Espanhol (Buenos Aires) | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (`qwen-tts` 0.1.1) | `vozes/qwen/lucia.wav` e `.txt` |
| Martín | Espanhol (Rosario) | idem | `vozes/qwen/martin.wav` e `.txt` |
| Diego | Espanhol (Madri) | idem | `vozes/qwen/diego.wav` e `.txt` |

**A regra principal:** as vozes em espanhol são as gravações de `vozes/qwen/`.
Não rode `vozes-qwen --refazer`: o modelo sorteia e cria uma voz diferente.

## De onde saíram as gravações em espanhol

São trechos de amostras do Gemini TTS, cortados em frases inteiras, com 0,5 s de
silêncio no fim, em WAV de 24 kHz, mono, 16 bits. O script é
[`referencias.py`](referencias.py). O que importa para a qualidade:

- o `.txt` precisa ser exatamente o que a gravação diz;
- nada de fala cortada no fim;
- listas de palavras soltas na gravação pioram o resultado.

## Ajustes da geração

| Ajuste | Valor |
| :--- | :--- |
| Precisão na T4 | `float32` (em `float16` o modelo entra em repetição nas falas longas) |
| Precisão em placa RTX recente | `bfloat16` |
| Lote | 4 falas |
| Fala marcada `[LENTO]` | esticada para 0,85 da velocidade |
| Formato do MP3 | 128 kbps, mono, 44,1 kHz, cerca de -19 LUFS |
