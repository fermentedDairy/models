# Ollama Model Benchmark Results
Date: Wed Dec  9 19:27:22 UTC 2026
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
| 1 | .197973 | 464.71 | 79.31 | 506 token(s) |
| 2 | .061126 | 65.44 | 78.92 | 320 token(s) |
| 3 | .055860 | 71.61 | 79.04 | 268 token(s) |
| Average | .1049 | 200.58 | 79.09 | 364 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.92 |
| Max Token Rate (tokens/s) | 79.31 |
| Jitter (tokens/s) | .39 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .193338 | 475.85 | 78.87 | 446 token(s) |
| 2 | .059044 | 67.75 | 79.14 | 552 token(s) |
| 3 | .055776 | 71.72 | 80.34 | 722 token(s) |
| Average | .1027 | 205.10 | 79.45 | 573 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.87 |
| Max Token Rate (tokens/s) | 80.34 |
| Jitter (tokens/s) | 1.47 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .063835 | 360.30 | 27.00 | 175 token(s) |
| 2 | .037979 | 26.33 | 27.20 | 174 token(s) |
| 3 | .038252 | 26.14 | 27.20 | 174 token(s) |
| Average | .0466 | 137.59 | 27.13 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.00 |
| Max Token Rate (tokens/s) | 27.20 |
| Jitter (tokens/s) | .20 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .058647 | 392.18 | 27.21 | 174 token(s) |
| 2 | .037810 | 26.45 | 27.18 | 206 token(s) |
| 3 | .037933 | 26.36 | 27.19 | 170 token(s) |
| Average | .0447 | 148.33 | 27.19 | 183 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.18 |
| Max Token Rate (tokens/s) | 27.21 |
| Jitter (tokens/s) | .03 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .216136 | 106.41 | 67.85 | 342 token(s) |
| 2 | .016703 | 59.87 | 67.52 | 267 token(s) |
| 3 | .017350 | 57.64 | 67.56 | 324 token(s) |
| Average | .0833 | 74.64 | 67.64 | 311 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 67.52 |
| Max Token Rate (tokens/s) | 67.85 |
| Jitter (tokens/s) | .33 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .239910 | 395.98 | 63.98 | 134 token(s) |
| 2 | .065287 | 61.27 | 76.16 | 121 token(s) |
| 3 | .056316 | 71.03 | 79.59 | 176 token(s) |
| Average | .1205 | 176.09 | 73.24 | 143 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 63.98 |
| Max Token Rate (tokens/s) | 79.59 |
| Jitter (tokens/s) | 15.61 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .197922 | 479.99 | 79.06 | 222 token(s) |
| 2 | .061672 | 64.86 | 79.20 | 114 token(s) |
| 3 | .055788 | 71.70 | 80.15 | 163 token(s) |
| Average | .1051 | 205.51 | 79.47 | 166 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 79.06 |
| Max Token Rate (tokens/s) | 80.15 |
| Jitter (tokens/s) | 1.09 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191232 | 496.78 | 79.24 | 128 token(s) |
| 2 | .061717 | 64.81 | 79.09 | 111 token(s) |
| 3 | .056200 | 71.17 | 78.88 | 186 token(s) |
| Average | .1030 | 210.92 | 79.07 | 141 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.88 |
| Max Token Rate (tokens/s) | 79.24 |
| Jitter (tokens/s) | .36 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .191007 | 497.36 | 80.71 | 112 token(s) |
| 2 | .060989 | 65.59 | 80.57 | 150 token(s) |
| 3 | .056246 | 71.12 | 80.60 | 111 token(s) |
| Average | .1027 | 211.35 | 80.62 | 124 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 80.57 |
| Max Token Rate (tokens/s) | 80.71 |
| Jitter (tokens/s) | .14 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .070091 | 356.68 | 84.65 | 190 token(s) |
| 2 | .012146 | 82.33 | 82.75 | 190 token(s) |
| 3 | .012197 | 81.99 | 84.00 | 194 token(s) |
| Average | .0314 | 173.66 | 83.80 | 191 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.75 |
| Max Token Rate (tokens/s) | 84.65 |
| Jitter (tokens/s) | 1.90 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068251 | 366.29 | 85.78 | 190 token(s) |
| 2 | .012122 | 82.49 | 84.79 | 190 token(s) |
| 3 | .012129 | 82.45 | 82.70 | 190 token(s) |
| Average | .0308 | 177.07 | 84.42 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.70 |
| Max Token Rate (tokens/s) | 85.78 |
| Jitter (tokens/s) | 3.08 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .071030 | 1098.13 | 92.57 | 651 token(s) |
| 2 | .041096 | 97.33 | 92.10 | 1542 token(s) |
| 3 | .037067 | 107.91 | 92.86 | 934 token(s) |
| Average | .0497 | 434.45 | 92.51 | 1042 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.10 |
| Max Token Rate (tokens/s) | 92.86 |
| Jitter (tokens/s) | .76 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067600 | 1153.85 | 92.92 | 701 token(s) |
| 2 | .042119 | 94.97 | 92.73 | 1083 token(s) |
| 3 | .036410 | 109.86 | 92.06 | 459 token(s) |
| Average | .0487 | 452.89 | 92.57 | 747 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 92.06 |
| Max Token Rate (tokens/s) | 92.92 |
| Jitter (tokens/s) | .86 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.1 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .234078 | 401.58 | 61.18 | 189 token(s) |
| 2 | .044567 | 89.75 | 62.28 | 189 token(s) |
| 3 | .044512 | 89.86 | 62.19 | 186 token(s) |
| Average | .1077 | 193.73 | 61.88 | 188 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.18 |
| Max Token Rate (tokens/s) | 62.28 |
| Jitter (tokens/s) | 1.10 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185427 | 506.94 | 62.60 | 189 token(s) |
| 2 | .044429 | 90.03 | 62.44 | 191 token(s) |
| 3 | .042711 | 93.65 | 62.44 | 191 token(s) |
| Average | .0908 | 230.20 | 62.49 | 190 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.44 |
| Max Token Rate (tokens/s) | 62.60 |
| Jitter (tokens/s) | .16 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .703146 | 203.37 | 17.29 | 224 token(s) |
| 2 | .134136 | 29.82 | 17.34 | 145 token(s) |
| 3 | .129031 | 31.00 | 17.26 | 340 token(s) |
| Average | .3221 | 88.06 | 17.29 | 236 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.26 |
| Max Token Rate (tokens/s) | 17.34 |
| Jitter (tokens/s) | .08 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .701109 | 203.96 | 17.26 | 691 token(s) |
| 2 | .133806 | 29.89 | 17.27 | 546 token(s) |
| 3 | .128764 | 31.06 | 17.27 | 556 token(s) |
| Average | .3212 | 88.30 | 17.26 | 597 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.26 |
| Max Token Rate (tokens/s) | 17.27 |
| Jitter (tokens/s) | .01 |


### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    caa08e2a9ba9    22 GB    100% GPU     12288      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .261130 | 160.84 | 51.21 | 413 token(s) |
| 2 | .095444 | 41.91 | 52.93 | 323 token(s) |
| 3 | .090626 | 44.14 | 49.02 | 499 token(s) |
| Average | .1490 | 82.29 | 51.05 | 411 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 49.02 |
| Max Token Rate (tokens/s) | 52.93 |
| Jitter (tokens/s) | 3.91 |


