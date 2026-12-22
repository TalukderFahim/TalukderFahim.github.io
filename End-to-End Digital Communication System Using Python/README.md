# End-to-End Digital Communication System Using Python

A complete digital link in Python: random bits, BPSK modulation, a channel with white Gaussian noise (AWGN), a threshold detector and an error counter. The measured bit error rate (BER) is compared with the theoretical curve.

![Bit error rate against Eb/N0, simulated points on the theoretical curve](Bit%20error%20rate.png)

## How it works

1. 100,000 random bits are mapped to symbols: 0 becomes -1, 1 becomes +1.
2. For each value of Eb/N0, Gaussian noise with variance N0/2 is added.
3. The receiver decides for 1 if the received value is above zero, otherwise for 0.
4. The share of wrong bits is the simulated BER. The theory is BER = ½ · erfc(√(Eb/N0)).

## Run it

```bash
pip install -r requirements.txt
```

```bash
python End-to-End_Digital_Communication_System_Using_Python.py
```

The script prints the table and shows the figure.

## Result

| Eb/N0 (dB) | Simulated BER | Theoretical BER |
|---:|---:|---:|
| 0 | 0.07804 | 0.07865 |
| 2 | 0.03751 | 0.03751 |
| 4 | 0.01242 | 0.01250 |
| 6 | 0.00240 | 0.00239 |
| 8 | 0.00020 | 0.00019 |
| 10 | 0.00001 | 0.00000 |
| 12 | 0.00000 | 0.00000 |

These are the values from the report. The bits and the noise are random, so every run gives slightly different numbers.

**Limit:** from 10 dB on, fewer than one error in 100,000 bits is expected, so this number of bits is too small to measure the error rate there.

## More

- Full report: [PDF, 6 pages](https://talukderfahim.github.io/End-to-End%20Digital%20Communication%20System%20Using%20Python.pdf)
- The code may be used under the [MIT License](../LICENSE).
- All my projects: https://talukderfahim.github.io/
