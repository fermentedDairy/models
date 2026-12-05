# Ollama Model Benchmark Results
Date: Sat Dec  5 07:05:35 UTC 2026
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
| fd-devstral-small-2-24b |
| fd-gpt-oss-20b |
| fd-ornith1.5-35b-base |
| fd-ornith1.5-35b-bigC |
| fd-ornith1.5-35b-smallC |
| fd-ornith1.5-35b-vision-base |
| fd-ornith1.5-35b-vision-bigC |
| fd-ornith1.5-35b-vision-smallC |
| fd-qwen3-coder-30b |
| fd-qwen3-coder-30b-base |
| fd-qwen3-coder-30b-ctx |
| fd-qwen3.5-4b |
| fd-qwen3.5-9b |
| fd-qwen3.8-27b-base |
| fd-qwen3.8-27b-bigC |
| fd-qwen3.8-27b-smallC |

Jitter is calculated as the difference between the maximum and minimum token rates observed across the benchmark runs.

### fd-agents-A1-35B

#### Model Statistics

```
NAME                       ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .273148 | 336.81 | 79.71 | 173 token(s) |
| 2 | .058879 | 67.94 | 80.88 | 500 token(s) |
| 3 | .055996 | 71.43 | 78.90 | 340 token(s) |
| Average | .1293 | 158.72 | 79.83 | 337 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.90 |
| Max Token Rate (tokens/s) | 80.88 |
| Jitter (tokens/s) | 1.98 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    5c7b2c839eec    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .060933 | 377.46 | 27.16 | 181 token(s) |
| 2 | .037783 | 26.47 | 27.20 | 174 token(s) |
| 3 | .037885 | 26.40 | 27.22 | 174 token(s) |
| Average | .0455 | 143.44 | 27.19 | 176 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.16 |
| Max Token Rate (tokens/s) | 27.22 |
| Jitter (tokens/s) | .06 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    796b9c80857d    12 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .210808 | 109.10 | 68.73 | 159 token(s) |
| 2 | .016539 | 60.46 | 68.17 | 261 token(s) |
| 3 | .016549 | 60.43 | 68.22 | 248 token(s) |
| Average | .0812 | 76.66 | 68.37 | 222 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 68.17 |
| Max Token Rate (tokens/s) | 68.73 |
| Jitter (tokens/s) | .56 |


### fd-ornith1.5-35b-base

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-base:latest    20d3be0ee3ad    21 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .198314 | 479.04 | 79.20 | 263 token(s) |
| 2 | .058910 | 67.90 | 79.78 | 286 token(s) |
| 3 | .056288 | 71.06 | 79.31 | 121 token(s) |
| Average | .1045 | 206.00 | 79.43 | 223 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 79.20 |
| Max Token Rate (tokens/s) | 79.78 |
| Jitter (tokens/s) | .58 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191660 | 495.67 | 80.62 | 170 token(s) |
| 2 | .058045 | 68.91 | 78.93 | 160 token(s) |
| 3 | .055618 | 71.92 | 78.84 | 324 token(s) |
| Average | .1017 | 212.16 | 79.46 | 218 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.84 |
| Max Token Rate (tokens/s) | 80.62 |
| Jitter (tokens/s) | 1.78 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191301 | 496.60 | 78.81 | 191 token(s) |
| 2 | .058103 | 68.84 | 79.35 | 140 token(s) |
| 3 | .054850 | 72.93 | 79.05 | 220 token(s) |
| Average | .1014 | 212.79 | 79.07 | 183 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.81 |
| Max Token Rate (tokens/s) | 79.35 |
| Jitter (tokens/s) | .54 |


### fd-ornith1.5-35b-vision-base

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-base:latest    85505dfdbfb1    21 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191179 | 496.92 | 79.98 | 153 token(s) |
| 2 | .058042 | 68.92 | 80.76 | 115 token(s) |
| 3 | .055389 | 72.22 | 79.09 | 117 token(s) |
| Average | .1015 | 212.68 | 79.94 | 128 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 79.09 |
| Max Token Rate (tokens/s) | 80.76 |
| Jitter (tokens/s) | 1.67 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191601 | 495.82 | 78.99 | 140 token(s) |
| 2 | .058494 | 68.38 | 79.08 | 125 token(s) |
| 3 | .055817 | 71.66 | 80.72 | 106 token(s) |
| Average | .1019 | 211.95 | 79.59 | 123 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.99 |
| Max Token Rate (tokens/s) | 80.72 |
| Jitter (tokens/s) | 1.73 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .194399 | 488.69 | 79.09 | 117 token(s) |
| 2 | .058067 | 68.89 | 78.90 | 122 token(s) |
| 3 | .055610 | 71.93 | 79.12 | 124 token(s) |
| Average | .1026 | 209.83 | 79.03 | 121 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.90 |
| Max Token Rate (tokens/s) | 79.12 |
| Jitter (tokens/s) | .22 |


### fd-qwen3-coder-30b

#### Model Statistics

```
NAME                         ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b:latest    9d7273b151f5    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068579 | 364.54 | 85.24 | 175 token(s) |
| 2 | .012142 | 82.36 | 85.01 | 187 token(s) |
| 3 | .012178 | 82.12 | 83.29 | 187 token(s) |
| Average | .0309 | 176.34 | 84.51 | 183 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 83.29 |
| Max Token Rate (tokens/s) | 85.24 |
| Jitter (tokens/s) | 1.95 |


### fd-qwen3-coder-30b-base

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-base:latest    70465b432715    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068398 | 365.51 | 85.92 | 175 token(s) |
| 2 | .012169 | 82.18 | 85.31 | 187 token(s) |
| 3 | .012146 | 82.33 | 85.22 | 187 token(s) |
| Average | .0309 | 176.67 | 85.48 | 183 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 85.22 |
| Max Token Rate (tokens/s) | 85.92 |
| Jitter (tokens/s) | .70 |


### fd-qwen3-coder-30b-ctx

#### Model Statistics

```
NAME                             ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-ctx:latest    1033236d5206    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068213 | 366.50 | 84.99 | 175 token(s) |
| 2 | .012120 | 82.51 | 83.29 | 184 token(s) |
| 3 | .012159 | 82.24 | 84.56 | 187 token(s) |
| Average | .0308 | 177.08 | 84.28 | 182 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 83.29 |
| Max Token Rate (tokens/s) | 84.99 |
| Jitter (tokens/s) | 1.70 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    7b7cae4d45bc    3.4 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .066501 | 1172.90 | 95.73 | 374 token(s) |
| 2 | .038782 | 103.14 | 95.39 | 859 token(s) |
| 3 | .036075 | 110.88 | 93.79 | 2804 token(s) |
| Average | .0471 | 462.30 | 94.97 | 1345 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 93.79 |
| Max Token Rate (tokens/s) | 95.73 |
| Jitter (tokens/s) | 1.94 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    2a5c36a62b7e    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .179323 | 524.19 | 62.49 | 196 token(s) |
| 2 | .044083 | 90.74 | 62.54 | 205 token(s) |
| 3 | .041724 | 95.87 | 62.27 | 198 token(s) |
| Average | .0883 | 236.93 | 62.43 | 199 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.27 |
| Max Token Rate (tokens/s) | 62.54 |
| Jitter (tokens/s) | .27 |


### fd-qwen3.8-27b-base

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-base:latest    8f4ec2e1840d    16 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .495928 | 211.72 | 45.27 | 422 token(s) |
| 2 | .145840 | 27.43 | 54.77 | 415 token(s) |
| 3 | .142873 | 28.00 | 51.04 | 318 token(s) |
| Average | .2615 | 89.05 | 50.36 | 385 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 45.27 |
| Max Token Rate (tokens/s) | 54.77 |
| Jitter (tokens/s) | 9.50 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    12375b501946    17 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .493291 | 212.86 | 55.70 | 300 token(s) |
| 2 | .145172 | 27.55 | 51.97 | 500 token(s) |
| 3 | .143002 | 27.97 | 46.66 | 80 token(s) |
| Average | .2604 | 89.46 | 51.44 | 293 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 46.66 |
| Max Token Rate (tokens/s) | 55.70 |
| Jitter (tokens/s) | 9.04 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    ccab35d7e9e8    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .494966 | 212.14 | 56.26 | 344 token(s) |
| 2 | .146327 | 27.34 | 54.00 | 351 token(s) |
| 3 | .142429 | 28.08 | 56.34 | 476 token(s) |
| Average | .2612 | 89.18 | 55.53 | 390 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 54.00 |
| Max Token Rate (tokens/s) | 56.34 |
| Jitter (tokens/s) | 2.34 |


