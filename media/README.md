# Sequence-to-Sequence and LSTM Manim Scenes

This directory contains Manim scenes that visualize sequence-to-sequence learning,
LSTM gates and cell-state updates, RNN versus LSTM behavior, source-sequence
reversal, and the associated experiment results.

## Scenes

| File | Scene | Topic |
| --- | --- | --- |
| `lstm_cell.py` | `LSTMCellMechanism` | Forget, input, candidate, and output gates |
| `lstm_mechanism_fixed.py` | `LSTMMechanism` | A staged walkthrough of one LSTM time step |
| `rnn_vs_lstm.py` | `RNNvsLSTM` | Vanishing gradients and long-term dependencies |
| `seq2seq.py` | `Seq2SeqArchitecture` | LSTM encoder-decoder architecture |
| `seq2seq_scenes.py` | `ArchitectureOverviewScene`, `EncoderScene`, `DecoderScene`, `SourceReversalScene`, `ExperimentResultsScene` | Modular, export-aware Seq2Seq scenes |
| `source_reversal.py` | `SourceSequenceReversal` | Original and reversed source ordering |
| `source_reversal_animation.py` | `SourceReversalFinal` | Recurrent encoder timeline and source-to-target alignment |
| `experiment_results.py` | `ExperimentResults` | Training curves and experimental summaries |

## Requirements

- Python 3.10 or later
- Manim Community Edition
- A configured LaTeX installation when rendering scenes that use `MathTex`

Install the project dependencies from the repository root:

```powershell
pip install -r requirements.txt
pip install manim
```

## Rendering

Run the commands from this directory. `-pql` previews a low-quality render,
while `-pqh` renders at high quality.

```powershell
manim -pql lstm_mechanism_fixed.py LSTMMechanism
manim -pql lstm_cell.py LSTMCellMechanism
manim -pql rnn_vs_lstm.py RNNvsLSTM
manim -pql seq2seq.py Seq2SeqArchitecture
manim -pql source_reversal.py SourceSequenceReversal
manim -pql source_reversal_animation.py SourceReversalFinal
manim -pql experiment_results.py ExperimentResults
```

Render the modular Seq2Seq presentation:

```powershell
manim -pql seq2seq_scenes.py ArchitectureOverviewScene
manim -pql seq2seq_scenes.py EncoderScene
manim -pql seq2seq_scenes.py DecoderScene
manim -pql seq2seq_scenes.py SourceReversalScene
manim -pql seq2seq_scenes.py ExperimentResultsScene
```

Manim writes rendered video and cached assets to the media cache directories
under this folder. These generated files, including partial movies, LaTeX files,
SVG text caches, and Python bytecode, should not be treated as source code.

## Experiment Data

`ExperimentResultsScene` can read real notebook output from:

```text
../results/training_history.csv
../results/metrics_summary.csv
```

Run the project notebook first to generate these CSV files. If the files are
missing, the scene displays a prompt to run the notebook instead of rendering
fabricated measurements.
