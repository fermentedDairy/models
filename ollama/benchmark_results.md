# Ollama Model Benchmark Results
Date: Sun Dec 20 14:07:58 UTC 2026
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
| fd-muse-glimmer1.5-30B |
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
| 1 | .191038 | 481.58 | 79.30 | 324 token(s) |
| 2 | .053331 | 75.00 | 79.24 | 272 token(s) |
| 3 | .050805 | 78.73 | 77.26 | 306 token(s) |
| Average | .0983 | 211.77 | 78.60 | 300 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.26 |
| Max Token Rate (tokens/s) | 79.30 |
| Jitter (tokens/s) | 2.04 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .186886 | 492.28 | 77.64 | 275 token(s) |
| 2 | .056877 | 70.33 | 77.34 | 249 token(s) |
| 3 | .050012 | 79.98 | 77.50 | 167 token(s) |
| Average | .0979 | 214.19 | 77.49 | 230 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.34 |
| Max Token Rate (tokens/s) | 77.64 |
| Jitter (tokens/s) | .30 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .066789 | 344.37 | 27.20 | 170 token(s) |
| 2 | .037695 | 26.53 | 27.17 | 172 token(s) |
| 3 | .037985 | 26.33 | 27.17 | 175 token(s) |
| Average | .0474 | 132.41 | 27.18 | 172 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.17 |
| Max Token Rate (tokens/s) | 27.20 |
| Jitter (tokens/s) | .03 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059256 | 388.15 | 27.16 | 175 token(s) |
| 2 | .037860 | 26.41 | 27.14 | 174 token(s) |
| 3 | .037908 | 26.38 | 27.14 | 172 token(s) |
| Average | .0450 | 146.98 | 27.14 | 173 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.14 |
| Max Token Rate (tokens/s) | 27.16 |
| Jitter (tokens/s) | .02 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .182777 | 125.84 | 18.20 | 257 token(s) |
| 2 | .021801 | 45.87 | 48.60 | 158 token(s) |
| 3 | .018002 | 55.55 | 66.60 | 269 token(s) |
| Average | .0741 | 75.75 | 44.46 | 228 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 18.20 |
| Max Token Rate (tokens/s) | 66.60 |
| Jitter (tokens/s) | 48.40 |


### fd-muse-glimmer1.5-30B

#### Model Statistics

```
NAME                             ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B:latest    1bbc9aa1713b    15 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .158582 | 145.04 | 25.24 | 436 token(s) |
| 2 | .120478 | 41.50 | 25.22 | 757 token(s) |
| 3 | .120544 | 41.48 | 25.22 | 571 token(s) |
| Average | .1332 | 76.00 | 25.22 | 588 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 25.22 |
| Max Token Rate (tokens/s) | 25.24 |
| Jitter (tokens/s) | .02 |


### fd-muse-glimmer1.5-30B-vision

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-vision:latest    2349f14f9a3c    2.8 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .166545 | 138.10 | 48.90 | 636 token(s) |
| 2 | .129901 | 38.49 | 53.54 | 672 token(s) |
| 3 | .129239 | 38.69 | 54.78 | 658 token(s) |
| Average | .1418 | 71.76 | 52.40 | 655 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 48.90 |
| Max Token Rate (tokens/s) | 54.78 |
| Jitter (tokens/s) | 5.88 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185072 | 513.31 | 77.34 | 203 token(s) |
| 2 | .053257 | 75.11 | 77.39 | 129 token(s) |
| 3 | .050237 | 79.62 | 77.17 | 136 token(s) |
| Average | .0961 | 222.68 | 77.30 | 156 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.17 |
| Max Token Rate (tokens/s) | 77.39 |
| Jitter (tokens/s) | .22 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189258 | 501.96 | 79.50 | 111 token(s) |
| 2 | .053068 | 75.37 | 79.00 | 154 token(s) |
| 3 | .050923 | 78.55 | 77.39 | 169 token(s) |
| Average | .0977 | 218.62 | 78.63 | 144 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.39 |
| Max Token Rate (tokens/s) | 79.50 |
| Jitter (tokens/s) | 2.11 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185933 | 510.94 | 77.59 | 130 token(s) |
| 2 | .056328 | 71.01 | 77.59 | 136 token(s) |
| 3 | .050874 | 78.63 | 79.16 | 126 token(s) |
| Average | .0977 | 220.19 | 78.11 | 130 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.59 |
| Max Token Rate (tokens/s) | 79.16 |
| Jitter (tokens/s) | 1.57 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192548 | 493.38 | 77.54 | 165 token(s) |
| 2 | .053524 | 74.73 | 77.42 | 192 token(s) |
| 3 | .051739 | 77.31 | 77.28 | 268 token(s) |
| Average | .0992 | 215.14 | 77.41 | 208 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.28 |
| Max Token Rate (tokens/s) | 77.54 |
| Jitter (tokens/s) | .26 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .076199 | 328.09 | 73.45 | 185 token(s) |
| 2 | .016226 | 61.63 | 79.64 | 190 token(s) |
| 3 | .012420 | 80.52 | 81.76 | 185 token(s) |
| Average | .0349 | 156.74 | 78.28 | 186 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 73.45 |
| Max Token Rate (tokens/s) | 81.76 |
| Jitter (tokens/s) | 8.31 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067511 | 370.31 | 82.54 | 179 token(s) |
| 2 | .012424 | 80.49 | 82.41 | 190 token(s) |
| 3 | .012440 | 80.39 | 83.25 | 186 token(s) |
| Average | .0307 | 177.06 | 82.73 | 185 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.41 |
| Max Token Rate (tokens/s) | 83.25 |
| Jitter (tokens/s) | .84 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067961 | 1147.72 | 92.05 | 1106 token(s) |
| 2 | .041792 | 95.71 | 91.74 | 844 token(s) |
| 3 | .037030 | 108.02 | 92.06 | 1027 token(s) |
| Average | .0489 | 450.48 | 91.95 | 992 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.74 |
| Max Token Rate (tokens/s) | 92.06 |
| Jitter (tokens/s) | .32 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068198 | 1143.73 | 91.77 | 604 token(s) |
| 2 | .041113 | 97.29 | 92.32 | 1151 token(s) |
| 3 | .036101 | 110.80 | 91.69 | 513 token(s) |
| Average | .0484 | 450.60 | 91.92 | 756 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.69 |
| Max Token Rate (tokens/s) | 92.32 |
| Jitter (tokens/s) | .63 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .251879 | 373.20 | 62.13 | 186 token(s) |
| 2 | .049198 | 81.30 | 61.92 | 186 token(s) |
| 3 | .044595 | 89.70 | 61.93 | 189 token(s) |
| Average | .1152 | 181.40 | 61.99 | 187 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.92 |
| Max Token Rate (tokens/s) | 62.13 |
| Jitter (tokens/s) | .21 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .188727 | 498.07 | 62.21 | 218 token(s) |
| 2 | .045173 | 88.55 | 62.05 | 191 token(s) |
| 3 | .042156 | 94.89 | 62.09 | 189 token(s) |
| Average | .0920 | 227.17 | 62.11 | 199 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.05 |
| Max Token Rate (tokens/s) | 62.21 |
| Jitter (tokens/s) | .16 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .745072 | 191.93 | 17.29 | 262 token(s) |
| 2 | .134515 | 29.74 | 17.27 | 354 token(s) |
| 3 | .129012 | 31.00 | 17.25 | 342 token(s) |
| Average | .3361 | 84.22 | 17.27 | 319 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.25 |
| Max Token Rate (tokens/s) | 17.29 |
| Jitter (tokens/s) | .04 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .700957 | 204.01 | 17.25 | 390 token(s) |
| 2 | .135150 | 29.60 | 17.22 | 616 token(s) |
| 3 | .128984 | 31.01 | 17.22 | 670 token(s) |
| Average | .3216 | 88.20 | 17.23 | 558 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.22 |
| Max Token Rate (tokens/s) | 17.25 |
| Jitter (tokens/s) | .03 |


### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .770936 | 54.48 | 56.17 | 505 token(s) |
| 2 | .087826 | 45.54 | 60.19 | 456 token(s) |
| 3 | .084457 | 47.36 | 60.72 | 334 token(s) |
| Average | .3144 | 49.12 | 59.02 | 431 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 56.17 |
| Max Token Rate (tokens/s) | 60.72 |
| Jitter (tokens/s) | 4.55 |


