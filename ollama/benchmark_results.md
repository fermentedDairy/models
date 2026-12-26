# Ollama Model Benchmark Results
Date: Sat Dec 26 10:55:58 UTC 2026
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
| fd-muse-glimmer1.5-30B-bigC |
| fd-muse-glimmer1.5-30B-smallC |
| fd-muse-glimmer1.5-30B-vision |
| fd-ornith1.5-35b-bigC |
| fd-ornith1.5-35b-smallC |
| fd-ornith1.5-35b-vision-bigC |
| fd-ornith1.5-35b-vision-smallC |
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
| 1 | .192781 | 477.23 | 79.04 | 263 token(s) |
| 2 | .060161 | 66.49 | 78.78 | 590 token(s) |
| 3 | .050863 | 78.64 | 78.22 | 378 token(s) |
| Average | .1012 | 207.45 | 78.68 | 410 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.22 |
| Max Token Rate (tokens/s) | 79.04 |
| Jitter (tokens/s) | .82 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189730 | 484.90 | 78.03 | 176 token(s) |
| 2 | .053663 | 74.54 | 78.74 | 579 token(s) |
| 3 | .050798 | 78.74 | 78.11 | 233 token(s) |
| Average | .0980 | 212.72 | 78.29 | 329 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.03 |
| Max Token Rate (tokens/s) | 78.74 |
| Jitter (tokens/s) | .71 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .083823 | 274.39 | 12.48 | 174 token(s) |
| 2 | .038571 | 25.93 | 26.58 | 175 token(s) |
| 3 | .043911 | 22.77 | 25.67 | 174 token(s) |
| Average | .0554 | 107.69 | 21.57 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 12.48 |
| Max Token Rate (tokens/s) | 26.58 |
| Jitter (tokens/s) | 14.10 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059102 | 389.16 | 27.20 | 175 token(s) |
| 2 | .037836 | 26.43 | 27.19 | 173 token(s) |
| 3 | .037995 | 26.32 | 27.21 | 175 token(s) |
| Average | .0449 | 147.30 | 27.20 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.19 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .02 |


### fd-muse-glimmer1.5-30B-bigC

#### Model Statistics

```
NAME                                  ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-bigC:latest    d8a88cdad694    2.7 GB    100% GPU     262144     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .153459 | 149.88 | 55.76 | 668 token(s) |
| 2 | .125210 | 39.93 | 57.54 | 568 token(s) |
| 3 | .125387 | 39.88 | 54.86 | 630 token(s) |
| Average | .1346 | 76.56 | 56.05 | 622 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 54.86 |
| Max Token Rate (tokens/s) | 57.54 |
| Jitter (tokens/s) | 2.68 |


### fd-muse-glimmer1.5-30B-smallC

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-smallC:latest    d7f9a319663e    2.5 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .152848 | 150.48 | 52.32 | 670 token(s) |
| 2 | .125361 | 39.88 | 59.12 | 534 token(s) |
| 3 | .125407 | 39.87 | 52.01 | 611 token(s) |
| Average | .1345 | 76.74 | 54.48 | 605 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 52.01 |
| Max Token Rate (tokens/s) | 59.12 |
| Jitter (tokens/s) | 7.11 |


### fd-muse-glimmer1.5-30B-vision

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-vision:latest    2349f14f9a3c    2.8 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .156776 | 146.71 | 54.59 | 837 token(s) |
| 2 | .125054 | 39.98 | 51.08 | 691 token(s) |
| 3 | .125360 | 39.89 | 58.78 | 692 token(s) |
| Average | .1357 | 75.52 | 54.81 | 740 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 51.08 |
| Max Token Rate (tokens/s) | 58.78 |
| Jitter (tokens/s) | 7.70 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .196229 | 484.13 | 78.95 | 149 token(s) |
| 2 | .057358 | 69.74 | 78.69 | 138 token(s) |
| 3 | .051641 | 77.46 | 79.32 | 114 token(s) |
| Average | .1017 | 210.44 | 78.98 | 133 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.69 |
| Max Token Rate (tokens/s) | 79.32 |
| Jitter (tokens/s) | .63 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192442 | 493.66 | 79.36 | 183 token(s) |
| 2 | .053957 | 74.13 | 79.66 | 112 token(s) |
| 3 | .051357 | 77.89 | 77.72 | 269 token(s) |
| Average | .0992 | 215.22 | 78.91 | 188 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.72 |
| Max Token Rate (tokens/s) | 79.66 |
| Jitter (tokens/s) | 1.94 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192079 | 494.59 | 77.90 | 172 token(s) |
| 2 | .053927 | 74.17 | 77.53 | 186 token(s) |
| 3 | .051309 | 77.96 | 77.92 | 118 token(s) |
| Average | .0991 | 215.57 | 77.78 | 158 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.53 |
| Max Token Rate (tokens/s) | 77.92 |
| Jitter (tokens/s) | .39 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185002 | 513.51 | 77.73 | 218 token(s) |
| 2 | .053425 | 74.87 | 77.63 | 216 token(s) |
| 3 | .050895 | 78.59 | 77.77 | 161 token(s) |
| Average | .0964 | 222.32 | 77.71 | 198 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.63 |
| Max Token Rate (tokens/s) | 77.77 |
| Jitter (tokens/s) | .14 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067732 | 1151.60 | 92.69 | 811 token(s) |
| 2 | .038984 | 102.61 | 93.15 | 1377 token(s) |
| 3 | .036445 | 109.75 | 93.08 | 710 token(s) |
| Average | .0477 | 454.65 | 92.97 | 966 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.69 |
| Max Token Rate (tokens/s) | 93.15 |
| Jitter (tokens/s) | .46 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .082732 | 942.80 | 91.64 | 478 token(s) |
| 2 | .071365 | 56.05 | 93.04 | 584 token(s) |
| 3 | .037853 | 105.67 | 92.32 | 597 token(s) |
| Average | .0639 | 368.17 | 92.33 | 553 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.64 |
| Max Token Rate (tokens/s) | 93.04 |
| Jitter (tokens/s) | 1.40 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .234004 | 401.70 | 62.60 | 202 token(s) |
| 2 | .048909 | 81.78 | 62.45 | 186 token(s) |
| 3 | .044660 | 89.57 | 61.81 | 192 token(s) |
| Average | .1091 | 191.01 | 62.28 | 193 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.81 |
| Max Token Rate (tokens/s) | 62.60 |
| Jitter (tokens/s) | .79 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .183015 | 513.62 | 62.40 | 189 token(s) |
| 2 | .046807 | 85.46 | 61.97 | 191 token(s) |
| 3 | .042144 | 94.91 | 62.33 | 189 token(s) |
| Average | .0906 | 231.33 | 62.23 | 189 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.97 |
| Max Token Rate (tokens/s) | 62.40 |
| Jitter (tokens/s) | .43 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 94.91 | 62.33 |  |
| 2 | N/A | 94.91 | 62.33 |  |
| 3 | N/A | 94.91 | 62.33 |  |

### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A | 94.91 | 62.33 |  |
| 2 | N/A | 94.91 | 62.33 |  |
| 3 | N/A | 94.91 | 62.33 |  |

### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .554405 | 75.76 | 57.67 | 466 token(s) |
| 2 | .089112 | 44.89 | 57.14 | 373 token(s) |
| 3 | .084887 | 47.12 | 59.34 | 420 token(s) |
| Average | .2428 | 55.92 | 58.05 | 419 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 57.14 |
| Max Token Rate (tokens/s) | 59.34 |
| Jitter (tokens/s) | 2.20 |


