# Ollama Model Benchmark Results
Date: Sun Dec 20 07:11:30 UTC 2026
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
| 1 | .237064 | 388.08 | 78.54 | 279 token(s) |
| 2 | .055864 | 71.60 | 78.20 | 286 token(s) |
| 3 | .050750 | 78.82 | 77.65 | 362 token(s) |
| Average | .1145 | 179.50 | 78.13 | 309 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.65 |
| Max Token Rate (tokens/s) | 78.54 |
| Jitter (tokens/s) | .89 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .187938 | 489.52 | 77.33 | 275 token(s) |
| 2 | .053407 | 74.90 | 77.24 | 295 token(s) |
| 3 | .050838 | 78.68 | 77.48 | 176 token(s) |
| Average | .0973 | 214.36 | 77.35 | 248 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.24 |
| Max Token Rate (tokens/s) | 77.48 |
| Jitter (tokens/s) | .24 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .080148 | 286.97 | 27.04 | 175 token(s) |
| 2 | .037899 | 26.39 | 27.16 | 175 token(s) |
| 3 | .037891 | 26.39 | 27.16 | 174 token(s) |
| Average | .0519 | 113.25 | 27.12 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.04 |
| Max Token Rate (tokens/s) | 27.16 |
| Jitter (tokens/s) | .12 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059253 | 388.17 | 27.17 | 175 token(s) |
| 2 | .037836 | 26.43 | 27.15 | 174 token(s) |
| 3 | .037878 | 26.40 | 27.15 | 174 token(s) |
| Average | .0449 | 147.00 | 27.15 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.15 |
| Max Token Rate (tokens/s) | 27.17 |
| Jitter (tokens/s) | .02 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .184540 | 124.63 | 17.10 | 228 token(s) |
| 2 | .021766 | 45.94 | 49.70 | 292 token(s) |
| 3 | .022344 | 44.75 | 66.06 | 261 token(s) |
| Average | .0762 | 71.77 | 44.28 | 260 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.10 |
| Max Token Rate (tokens/s) | 66.06 |
| Jitter (tokens/s) | 48.96 |


### fd-muse-glimmer1.5-30B

#### Model Statistics

```
NAME                             ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B:latest    b70b0bf37dea    15 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .163496 | 140.68 | 25.17 | 636 token(s) |
| 2 | .120936 | 41.34 | 25.18 | 612 token(s) |
| 3 | .121653 | 41.10 | 25.22 | 587 token(s) |
| Average | .1353 | 74.37 | 25.19 | 611 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 25.17 |
| Max Token Rate (tokens/s) | 25.22 |
| Jitter (tokens/s) | .05 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .190815 | 497.86 | 78.03 | 148 token(s) |
| 2 | .055660 | 71.86 | 77.26 | 142 token(s) |
| 3 | .050703 | 78.89 | 77.54 | 246 token(s) |
| Average | .0990 | 216.20 | 77.61 | 178 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.26 |
| Max Token Rate (tokens/s) | 78.03 |
| Jitter (tokens/s) | .77 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185563 | 511.96 | 77.63 | 120 token(s) |
| 2 | .056372 | 70.96 | 77.34 | 138 token(s) |
| 3 | .050880 | 78.62 | 79.05 | 197 token(s) |
| Average | .0976 | 220.51 | 78.00 | 151 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.34 |
| Max Token Rate (tokens/s) | 79.05 |
| Jitter (tokens/s) | 1.71 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185000 | 513.51 | 78.57 | 142 token(s) |
| 2 | .056142 | 71.25 | 78.14 | 121 token(s) |
| 3 | .050257 | 79.59 | 77.55 | 138 token(s) |
| Average | .0971 | 221.45 | 78.08 | 133 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.55 |
| Max Token Rate (tokens/s) | 78.57 |
| Jitter (tokens/s) | 1.02 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189338 | 501.75 | 77.38 | 186 token(s) |
| 2 | .057501 | 69.56 | 77.38 | 160 token(s) |
| 3 | .050942 | 78.52 | 77.82 | 131 token(s) |
| Average | .0992 | 216.61 | 77.52 | 159 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.38 |
| Max Token Rate (tokens/s) | 77.82 |
| Jitter (tokens/s) | .44 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .069491 | 359.76 | 82.56 | 185 token(s) |
| 2 | .013856 | 72.17 | 82.94 | 190 token(s) |
| 3 | .012479 | 80.13 | 83.00 | 190 token(s) |
| Average | .0319 | 170.68 | 82.83 | 188 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.56 |
| Max Token Rate (tokens/s) | 83.00 |
| Jitter (tokens/s) | .44 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .070009 | 357.10 | 82.84 | 185 token(s) |
| 2 | .012386 | 80.74 | 83.13 | 189 token(s) |
| 3 | .012500 | 80.00 | 81.66 | 185 token(s) |
| Average | .0316 | 172.61 | 82.54 | 186 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 81.66 |
| Max Token Rate (tokens/s) | 83.13 |
| Jitter (tokens/s) | 1.47 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068681 | 1135.69 | 91.50 | 1355 token(s) |
| 2 | .048296 | 82.82 | 91.88 | 700 token(s) |
| 3 | .036623 | 109.22 | 91.70 | 1458 token(s) |
| Average | .0512 | 442.57 | 91.69 | 1171 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.50 |
| Max Token Rate (tokens/s) | 91.88 |
| Jitter (tokens/s) | .38 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .069601 | 1120.67 | 90.99 | 2804 token(s) |
| 2 | .045451 | 88.01 | 91.77 | 740 token(s) |
| 3 | .036655 | 109.13 | 92.14 | 686 token(s) |
| Average | .0505 | 439.27 | 91.63 | 1410 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 90.99 |
| Max Token Rate (tokens/s) | 92.14 |
| Jitter (tokens/s) | 1.15 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .198426 | 473.73 | 62.01 | 189 token(s) |
| 2 | .044763 | 89.36 | 62.05 | 191 token(s) |
| 3 | .042238 | 94.70 | 61.99 | 249 token(s) |
| Average | .0951 | 219.26 | 62.01 | 209 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.99 |
| Max Token Rate (tokens/s) | 62.05 |
| Jitter (tokens/s) | .06 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .175946 | 534.25 | 62.08 | 187 token(s) |
| 2 | .047807 | 83.67 | 61.94 | 189 token(s) |
| 3 | .042491 | 94.14 | 62.06 | 186 token(s) |
| Average | .0887 | 237.35 | 62.02 | 187 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.94 |
| Max Token Rate (tokens/s) | 62.08 |
| Jitter (tokens/s) | .14 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .708787 | 201.75 | 17.19 | 622 token(s) |
| 2 | .153609 | 26.04 | 17.20 | 668 token(s) |
| 3 | .128704 | 31.08 | 17.23 | 537 token(s) |
| Average | .3303 | 86.29 | 17.20 | 609 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.19 |
| Max Token Rate (tokens/s) | 17.23 |
| Jitter (tokens/s) | .04 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .694462 | 205.91 | 17.21 | 556 token(s) |
| 2 | .132298 | 30.23 | 17.23 | 303 token(s) |
| 3 | .129294 | 30.94 | 17.24 | 279 token(s) |
| Average | .3186 | 89.02 | 17.22 | 379 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.21 |
| Max Token Rate (tokens/s) | 17.24 |
| Jitter (tokens/s) | .03 |


### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 4.36809 | 9.62 | 32.99 | 397 token(s) |
| 2 | .098552 | 40.59 | 34.51 | 473 token(s) |
| 3 | .088946 | 44.97 | 29.77 | 491 token(s) |
| Average | 1.5185 | 31.72 | 32.42 | 453 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 29.77 |
| Max Token Rate (tokens/s) | 34.51 |
| Jitter (tokens/s) | 4.74 |


