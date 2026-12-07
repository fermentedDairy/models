# Ollama Model Benchmark Results
Date: Sun Dec  6 21:34:35 UTC 2026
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

Jitter is calculated as the difference between the maximum and minimum token rates observed across the benchmark runs.

### fd-agents-A1-35B

#### Model Statistics

```
NAME                       ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B:latest    3fd776e5a86e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .216117 | 425.70 | 25.91 | 288 token(s) |
| 2 | .058773 | 68.06 | 53.04 | 505 token(s) |
| 3 | .056263 | 71.09 | 80.00 | 307 token(s) |
| Average | .1103 | 188.28 | 52.98 | 366 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 25.91 |
| Max Token Rate (tokens/s) | 80.00 |
| Jitter (tokens/s) | 54.09 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192192 | 478.69 | 78.94 | 250 token(s) |
| 2 | .058618 | 68.24 | 79.74 | 294 token(s) |
| 3 | .056619 | 70.65 | 80.32 | 176 token(s) |
| Average | .1024 | 205.86 | 79.66 | 240 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.94 |
| Max Token Rate (tokens/s) | 80.32 |
| Jitter (tokens/s) | 1.38 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .058520 | 393.03 | 27.21 | 176 token(s) |
| 2 | .037797 | 26.46 | 27.19 | 174 token(s) |
| 3 | .037837 | 26.43 | 27.19 | 174 token(s) |
| Average | .0447 | 148.64 | 27.19 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.19 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .02 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .058559 | 392.77 | 27.21 | 174 token(s) |
| 2 | .037867 | 26.41 | 27.20 | 175 token(s) |
| 3 | .037759 | 26.48 | 27.20 | 177 token(s) |
| Average | .0447 | 148.55 | 27.20 | 175 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.20 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .01 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .224338 | 102.52 | 67.69 | 239 token(s) |
| 2 | .016652 | 60.05 | 67.57 | 217 token(s) |
| 3 | .017505 | 57.13 | 67.61 | 330 token(s) |
| Average | .0861 | 73.23 | 67.62 | 262 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 67.57 |
| Max Token Rate (tokens/s) | 67.69 |
| Jitter (tokens/s) | .12 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .844064 | 112.55 | 55.04 | 147 token(s) |
| 2 | .059370 | 67.37 | 74.11 | 134 token(s) |
| 3 | .075328 | 53.10 | 69.21 | 112 token(s) |
| Average | .3262 | 77.67 | 66.12 | 131 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 55.04 |
| Max Token Rate (tokens/s) | 74.11 |
| Jitter (tokens/s) | 19.07 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192702 | 492.99 | 78.67 | 124 token(s) |
| 2 | .058655 | 68.20 | 79.00 | 137 token(s) |
| 3 | .055871 | 71.59 | 78.59 | 141 token(s) |
| Average | .1024 | 210.92 | 78.75 | 134 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.59 |
| Max Token Rate (tokens/s) | 79.00 |
| Jitter (tokens/s) | .41 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .190518 | 498.64 | 78.81 | 346 token(s) |
| 2 | .058554 | 68.31 | 79.00 | 120 token(s) |
| 3 | .056124 | 71.27 | 78.78 | 128 token(s) |
| Average | .1017 | 212.74 | 78.86 | 198 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.78 |
| Max Token Rate (tokens/s) | 79.00 |
| Jitter (tokens/s) | .22 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .194546 | 488.32 | 78.85 | 190 token(s) |
| 2 | .059022 | 67.77 | 79.09 | 132 token(s) |
| 3 | .055888 | 71.57 | 80.50 | 125 token(s) |
| Average | .1031 | 209.22 | 79.48 | 149 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.85 |
| Max Token Rate (tokens/s) | 80.50 |
| Jitter (tokens/s) | 1.65 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068223 | 366.45 | 85.61 | 190 token(s) |
| 2 | .012189 | 82.04 | 84.62 | 190 token(s) |
| 3 | .012189 | 82.04 | 82.84 | 190 token(s) |
| Average | .0308 | 176.84 | 84.35 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.84 |
| Max Token Rate (tokens/s) | 85.61 |
| Jitter (tokens/s) | 2.77 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068280 | 366.14 | 85.61 | 190 token(s) |
| 2 | .012325 | 81.14 | 84.60 | 190 token(s) |
| 3 | .012135 | 82.41 | 84.51 | 190 token(s) |
| Average | .0309 | 176.56 | 84.90 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 84.51 |
| Max Token Rate (tokens/s) | 85.61 |
| Jitter (tokens/s) | 1.10 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .070775 | 1102.08 | 92.80 | 737 token(s) |
| 2 | .039344 | 101.67 | 92.89 | 1255 token(s) |
| 3 | .036567 | 109.39 | 92.60 | 1082 token(s) |
| Average | .0488 | 437.71 | 92.76 | 1024 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.60 |
| Max Token Rate (tokens/s) | 92.89 |
| Jitter (tokens/s) | .29 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .072050 | 1082.58 | 92.91 | 835 token(s) |
| 2 | .038917 | 102.78 | 92.69 | 737 token(s) |
| 3 | .036270 | 110.28 | 93.06 | 656 token(s) |
| Average | .0490 | 431.88 | 92.88 | 742 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.69 |
| Max Token Rate (tokens/s) | 93.06 |
| Jitter (tokens/s) | .37 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.1 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .177908 | 528.36 | 62.39 | 191 token(s) |
| 2 | .044554 | 89.78 | 62.16 | 203 token(s) |
| 3 | .042113 | 94.98 | 62.50 | 193 token(s) |
| Average | .0881 | 237.70 | 62.35 | 195 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.16 |
| Max Token Rate (tokens/s) | 62.50 |
| Jitter (tokens/s) | .34 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .216464 | 434.25 | 62.42 | 192 token(s) |
| 2 | .044774 | 89.34 | 62.41 | 193 token(s) |
| 3 | .042900 | 93.24 | 62.33 | 191 token(s) |
| Average | .1013 | 205.61 | 62.38 | 192 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.33 |
| Max Token Rate (tokens/s) | 62.42 |
| Jitter (tokens/s) | .09 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .703737 | 203.20 | 17.27 | 408 token(s) |
| 2 | .131002 | 30.53 | 17.28 | 347 token(s) |
| 3 | .128821 | 31.05 | 17.30 | 270 token(s) |
| Average | .3211 | 88.26 | 17.28 | 341 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.27 |
| Max Token Rate (tokens/s) | 17.30 |
| Jitter (tokens/s) | .03 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .699835 | 204.33 | 17.26 | 735 token(s) |
| 2 | .131324 | 30.46 | 17.29 | 384 token(s) |
| 3 | .128223 | 31.20 | 17.31 | 247 token(s) |
| Average | .3197 | 88.66 | 17.28 | 455 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.26 |
| Max Token Rate (tokens/s) | 17.31 |
| Jitter (tokens/s) | .05 |


