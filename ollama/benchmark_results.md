# Ollama Model Benchmark Results
Date: Thu Dec 10 05:52:50 UTC 2026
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
| 1 | .203567 | 451.94 | 79.30 | 175 token(s) |
| 2 | .059902 | 66.78 | 79.20 | 969 token(s) |
| 3 | .057041 | 70.12 | 78.27 | 266 token(s) |
| Average | .1068 | 196.28 | 78.92 | 470 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.27 |
| Max Token Rate (tokens/s) | 79.30 |
| Jitter (tokens/s) | 1.03 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .194581 | 472.81 | 80.70 | 207 token(s) |
| 2 | .060312 | 66.32 | 79.53 | 509 token(s) |
| 3 | .056600 | 70.67 | 80.23 | 863 token(s) |
| Average | .1038 | 203.26 | 80.15 | 526 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 79.53 |
| Max Token Rate (tokens/s) | 80.70 |
| Jitter (tokens/s) | 1.17 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .061148 | 376.14 | 26.87 | 174 token(s) |
| 2 | .037948 | 26.35 | 27.21 | 174 token(s) |
| 3 | .038276 | 26.13 | 27.17 | 175 token(s) |
| Average | .0457 | 142.87 | 27.08 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 26.87 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .34 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .058819 | 391.03 | 27.21 | 174 token(s) |
| 2 | .037677 | 26.54 | 27.19 | 174 token(s) |
| 3 | .037919 | 26.37 | 27.19 | 175 token(s) |
| Average | .0448 | 147.98 | 27.19 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.19 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .02 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185223 | 124.17 | 67.76 | 303 token(s) |
| 2 | .016636 | 60.11 | 67.87 | 254 token(s) |
| 3 | .017695 | 56.51 | 67.99 | 316 token(s) |
| Average | .0731 | 80.26 | 67.87 | 291 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 67.76 |
| Max Token Rate (tokens/s) | 67.99 |
| Jitter (tokens/s) | .23 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .218063 | 435.65 | 78.70 | 148 token(s) |
| 2 | .060731 | 65.86 | 77.56 | 239 token(s) |
| 3 | .056152 | 71.24 | 79.25 | 151 token(s) |
| Average | .1116 | 190.91 | 78.50 | 179 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.56 |
| Max Token Rate (tokens/s) | 79.25 |
| Jitter (tokens/s) | 1.69 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .196776 | 482.78 | 79.04 | 141 token(s) |
| 2 | .061467 | 65.08 | 78.74 | 201 token(s) |
| 3 | .056085 | 71.32 | 78.93 | 138 token(s) |
| Average | .1047 | 206.39 | 78.90 | 160 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.74 |
| Max Token Rate (tokens/s) | 79.04 |
| Jitter (tokens/s) | .30 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .195290 | 486.46 | 80.57 | 161 token(s) |
| 2 | .058976 | 67.82 | 80.51 | 125 token(s) |
| 3 | .055463 | 72.12 | 80.69 | 137 token(s) |
| Average | .1032 | 208.80 | 80.59 | 141 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 80.51 |
| Max Token Rate (tokens/s) | 80.69 |
| Jitter (tokens/s) | .18 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .198497 | 478.60 | 78.75 | 137 token(s) |
| 2 | .058107 | 68.84 | 78.69 | 148 token(s) |
| 3 | .055979 | 71.46 | 78.72 | 147 token(s) |
| Average | .1041 | 206.30 | 78.72 | 144 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.69 |
| Max Token Rate (tokens/s) | 78.75 |
| Jitter (tokens/s) | .06 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .089733 | 278.60 | 80.71 | 189 token(s) |
| 2 | .012213 | 81.88 | 83.26 | 190 token(s) |
| 3 | .012222 | 81.82 | 84.74 | 190 token(s) |
| Average | .0380 | 147.43 | 82.90 | 189 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 80.71 |
| Max Token Rate (tokens/s) | 84.74 |
| Jitter (tokens/s) | 4.03 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068102 | 367.10 | 85.30 | 190 token(s) |
| 2 | .012195 | 82.00 | 84.94 | 190 token(s) |
| 3 | .012457 | 80.28 | 84.93 | 190 token(s) |
| Average | .0309 | 176.46 | 85.05 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 84.93 |
| Max Token Rate (tokens/s) | 85.30 |
| Jitter (tokens/s) | .37 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067711 | 1151.95 | 92.71 | 1038 token(s) |
| 2 | .039157 | 102.15 | 92.16 | 990 token(s) |
| 3 | .036160 | 110.62 | 92.82 | 1202 token(s) |
| Average | .0476 | 454.90 | 92.56 | 1076 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.16 |
| Max Token Rate (tokens/s) | 92.82 |
| Jitter (tokens/s) | .66 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067674 | 1152.58 | 92.96 | 928 token(s) |
| 2 | .042471 | 94.18 | 92.00 | 982 token(s) |
| 3 | .036078 | 110.87 | 92.94 | 747 token(s) |
| Average | .0487 | 452.54 | 92.63 | 885 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.00 |
| Max Token Rate (tokens/s) | 92.96 |
| Jitter (tokens/s) | .96 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.1 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189410 | 496.28 | 62.40 | 189 token(s) |
| 2 | .045237 | 88.42 | 62.37 | 189 token(s) |
| 3 | .042336 | 94.48 | 62.34 | 191 token(s) |
| Average | .0923 | 226.39 | 62.37 | 189 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.34 |
| Max Token Rate (tokens/s) | 62.40 |
| Jitter (tokens/s) | .06 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .184091 | 510.62 | 62.26 | 189 token(s) |
| 2 | .048500 | 82.47 | 62.48 | 191 token(s) |
| 3 | .042836 | 93.38 | 62.20 | 191 token(s) |
| Average | .0918 | 228.82 | 62.31 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.20 |
| Max Token Rate (tokens/s) | 62.48 |
| Jitter (tokens/s) | .28 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .696728 | 205.25 | 17.19 | 643 token(s) |
| 2 | .131663 | 30.38 | 17.27 | 315 token(s) |
| 3 | .128743 | 31.07 | 17.22 | 766 token(s) |
| Average | .3190 | 88.90 | 17.22 | 574 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.19 |
| Max Token Rate (tokens/s) | 17.27 |
| Jitter (tokens/s) | .08 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .693898 | 206.08 | 17.25 | 569 token(s) |
| 2 | .131282 | 30.47 | 17.26 | 439 token(s) |
| 3 | .128735 | 31.07 | 17.32 | 180 token(s) |
| Average | .3179 | 89.20 | 17.27 | 396 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.25 |
| Max Token Rate (tokens/s) | 17.32 |
| Jitter (tokens/s) | .07 |


### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .821920 | 51.10 | 45.55 | 432 token(s) |
| 2 | .098828 | 40.47 | 50.70 | 335 token(s) |
| 3 | .093015 | 43.00 | 52.06 | 493 token(s) |
| Average | .3379 | 44.85 | 49.43 | 420 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 45.55 |
| Max Token Rate (tokens/s) | 52.06 |
| Jitter (tokens/s) | 6.51 |


