# Ollama Model Benchmark Results
Date: Sat Dec 26 01:11:29 UTC 2026
System Specs:
- CPU:                              AMD Ryzen 5 5500
- RAM: 30Gi
- OS: Linux 6.17.0-41-generic
- GPU: Intel Corporation Battlemage G21 [Intel Graphics]

Prompt: *"Write a short kotlin function that calculates the nth Fibonacci number. Use a recursive function without memoisation."*

## Models Benchmarked
| Model |
| :--- |
| fd-agents-A1-35B |
| fd-agents-A1-35B-vision |
| fd-devstral-small-2-24b |
| fd-devstral-small-2-24b-vision |
| fd-gpt-oss-20b |
| fd-muse-glimmer1.5-30B-bigC |
| fd-muse-glimmer1.5-30B-smallC |
| fd-muse-glimmer1.5-30B-vision |
| fd-ornith1.5-35b-bigC |
| fd-ornith1.5-35b-smallC |
| fd-ornith1.5-35b-vision-bigC |
| fd-ornith1.5-35b-vision-smallC |
| fd-qwen3-coder-30b-bigC |
| fd-qwen3-coder-30b-smallC |
| fd-qwen3.5-4b |
| fd-qwen3.5-4b-vision |
| fd-qwen3.5-9b |
| fd-qwen3.5-9b-vision |
| fd-qwen3.8-27b-bigC |
| fd-qwen3.8-27b-smallC |
| fd-qwen4-35b |

Jitter is calculated as the difference between the maximum and minimum token rates observed across the benchmark runs.

### fd-agents-A1-35B

#### Model Statistics

```
NAME                       ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B:latest    3fd776e5a86e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189188 | 486.29 | 77.61 | 427 token(s) |
| 2 | .057005 | 70.17 | 77.68 | 305 token(s) |
| 3 | .051276 | 78.01 | 78.67 | 753 token(s) |
| Average | .0991 | 211.49 | 77.98 | 495 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.61 |
| Max Token Rate (tokens/s) | 78.67 |
| Jitter (tokens/s) | 1.06 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .190794 | 482.20 | 77.47 | 292 token(s) |
| 2 | .053477 | 74.80 | 78.37 | 303 token(s) |
| 3 | .050882 | 78.61 | 78.08 | 413 token(s) |
| Average | .0983 | 211.87 | 77.97 | 336 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.47 |
| Max Token Rate (tokens/s) | 78.37 |
| Jitter (tokens/s) | .90 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .063052 | 364.78 | 15.50 | 174 token(s) |
| 2 | .037701 | 26.52 | 24.58 | 174 token(s) |
| 3 | .042767 | 23.38 | 25.67 | 174 token(s) |
| Average | .0478 | 138.22 | 21.91 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 15.50 |
| Max Token Rate (tokens/s) | 25.67 |
| Jitter (tokens/s) | 10.17 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .074305 | 309.54 | 27.07 | 174 token(s) |
| 2 | .037774 | 26.47 | 27.17 | 176 token(s) |
| 3 | .038311 | 26.10 | 27.18 | 174 token(s) |
| Average | .0501 | 120.70 | 27.14 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.07 |
| Max Token Rate (tokens/s) | 27.18 |
| Jitter (tokens/s) | .11 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 26.10 | 27.18 |  |
| 2 | N/A | 26.10 | 27.18 |  |
| 3 | N/A | 26.10 | 27.18 |  |

### fd-muse-glimmer1.5-30B-bigC

#### Model Statistics

```
NAME                                  ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-bigC:latest    d8a88cdad694    2.7 GB    100% GPU     262144     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .178607 | 128.77 | 53.16 | 732 token(s) |
| 2 | .125529 | 39.83 | 56.10 | 589 token(s) |
| 3 | .125701 | 39.78 | 53.50 | 800 token(s) |
| Average | .1432 | 69.46 | 54.25 | 707 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 53.16 |
| Max Token Rate (tokens/s) | 56.10 |
| Jitter (tokens/s) | 2.94 |


### fd-muse-glimmer1.5-30B-smallC

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-smallC:latest    d7f9a319663e    2.5 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .174187 | 132.04 | 54.41 | 567 token(s) |
| 2 | .125456 | 39.85 | 55.08 | 749 token(s) |
| 3 | .125454 | 39.86 | 54.83 | 770 token(s) |
| Average | .1416 | 70.58 | 54.77 | 695 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 54.41 |
| Max Token Rate (tokens/s) | 55.08 |
| Jitter (tokens/s) | .67 |


### fd-muse-glimmer1.5-30B-vision

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-vision:latest    2349f14f9a3c    2.8 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .157691 | 145.85 | 26.46 | 578 token(s) |
| 2 | .130704 | 38.25 | 34.35 | 503 token(s) |
| 3 | .144416 | 34.62 | 14.25 | 666 token(s) |
| Average | .1442 | 72.90 | 25.02 | 582 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 14.25 |
| Max Token Rate (tokens/s) | 34.35 |
| Jitter (tokens/s) | 20.10 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192393 | 493.78 | 78.20 | 193 token(s) |
| 2 | .057436 | 69.64 | 77.87 | 143 token(s) |
| 3 | .050816 | 78.72 | 77.56 | 129 token(s) |
| Average | .1002 | 214.04 | 77.87 | 155 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.56 |
| Max Token Rate (tokens/s) | 78.20 |
| Jitter (tokens/s) | .64 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .187889 | 505.62 | 77.58 | 164 token(s) |
| 2 | .054329 | 73.63 | 77.28 | 202 token(s) |
| 3 | .051018 | 78.40 | 77.66 | 157 token(s) |
| Average | .0977 | 219.21 | 77.50 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.28 |
| Max Token Rate (tokens/s) | 77.66 |
| Jitter (tokens/s) | .38 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .186688 | 508.87 | 79.32 | 151 token(s) |
| 2 | .054163 | 73.85 | 78.97 | 126 token(s) |
| 3 | .051363 | 77.88 | 79.17 | 116 token(s) |
| Average | .0974 | 220.20 | 79.15 | 131 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.97 |
| Max Token Rate (tokens/s) | 79.32 |
| Jitter (tokens/s) | .35 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192606 | 493.23 | 78.17 | 206 token(s) |
| 2 | .053948 | 74.15 | 79.06 | 143 token(s) |
| 3 | .051103 | 78.27 | 78.46 | 254 token(s) |
| Average | .0992 | 215.21 | 78.56 | 201 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.17 |
| Max Token Rate (tokens/s) | 79.06 |
| Jitter (tokens/s) | .89 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 78.27 | 78.46 |  |
| 2 | N/A | 78.27 | 78.46 |  |
| 3 | N/A | 78.27 | 78.46 |  |

### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 78.27 | 78.46 |  |
| 2 | N/A | 78.27 | 78.46 |  |
| 3 | N/A | 78.27 | 78.46 |  |

### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .081414 | 958.07 | 49.94 | 492 token(s) |
| 2 | .097214 | 41.15 | 80.43 | 555 token(s) |
| 3 | .037629 | 106.30 | 60.71 | 1030 token(s) |
| Average | .0720 | 368.50 | 63.69 | 692 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 49.94 |
| Max Token Rate (tokens/s) | 80.43 |
| Jitter (tokens/s) | 30.49 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .096310 | 809.88 | 40.70 | 402 token(s) |
| 2 | .054837 | 72.94 | 50.67 | 1853 token(s) |
| 3 | .036832 | 108.60 | 58.36 | 1049 token(s) |
| Average | .0626 | 330.47 | 49.91 | 1101 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 40.70 |
| Max Token Rate (tokens/s) | 58.36 |
| Jitter (tokens/s) | 17.66 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .188573 | 498.48 | 62.15 | 190 token(s) |
| 2 | .047295 | 84.58 | 62.07 | 190 token(s) |
| 3 | .043735 | 91.46 | 61.97 | 198 token(s) |
| Average | .0932 | 224.84 | 62.06 | 192 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.97 |
| Max Token Rate (tokens/s) | 62.15 |
| Jitter (tokens/s) | .18 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .186660 | 503.59 | 62.07 | 205 token(s) |
| 2 | .049413 | 80.95 | 62.13 | 201 token(s) |
| 3 | .042017 | 95.20 | 62.19 | 191 token(s) |
| Average | .0926 | 226.58 | 62.13 | 199 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.07 |
| Max Token Rate (tokens/s) | 62.19 |
| Jitter (tokens/s) | .12 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 95.20 | 62.19 |  |
| 2 | N/A | 95.20 | 62.19 |  |
| 3 | N/A | 95.20 | 62.19 |  |

### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 95.20 | 62.19 |  |
| 2 | N/A | 95.20 | 62.19 |  |
| 3 | N/A | 95.20 | 62.19 |  |

### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .739588 | 56.79 | 28.41 | 557 token(s) |
| 2 | .092444 | 43.27 | 27.75 | 432 token(s) |
| 3 | .084242 | 47.48 | 32.01 | 393 token(s) |
| Average | .3054 | 49.18 | 29.39 | 460 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.75 |
| Max Token Rate (tokens/s) | 32.01 |
| Jitter (tokens/s) | 4.26 |


