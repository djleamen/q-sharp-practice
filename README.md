# Q# practice

A self-teaching path through Q#, one small program at a time. Everything runs on
a local simulator: no Azure account or quantum hardware needed.

| Exercise | What it shows |
|---|---|
| [`1/Main.qs`](1/Main.qs) | Put one qubit in superposition with `H`, entangle a second with `CNOT`, and dump the state before measuring |
| [`2/Bell.qs`](2/Bell.qs) | Set two qubits to known states and measure them 1,000 times: the result never varies |
| [`3/Entangle.qs`](3/Entangle.qs) | The same loop with `H` and `CNOT`: each qubit is a 50/50 coin flip, yet the two always agree |

## Run it

With Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python run.py 1                # or 2, or 3
```

Or open a `.qs` file in VS Code with the
[Microsoft Quantum Development Kit](https://marketplace.visualstudio.com/items?itemName=quantum.qsharp-lang-vscode)
extension and choose **Run** above `Main`.

![Output of the three exercises](docs/output.png)

Exercises 1 and 3 measure random outcomes, so your counts will differ. The last
line of exercise 3 will not: entangled qubits agree every time.
