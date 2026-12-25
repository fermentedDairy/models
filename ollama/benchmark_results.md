# Ollama Model Benchmark Results
Date: Fri Dec 25 22:10:10 UTC 2026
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
| 1 | .230966 | 398.33 | 31.90 | 247 token(s) |
| 2 | .058249 | 68.67 | 46.96 | 467 token(s) |
| 3 | .051641 | 77.46 | 60.75 | 369 token(s) |
| Average | .1136 | 181.48 | 46.53 | 361 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 31.90 |
| Max Token Rate (tokens/s) | 60.75 |
| Jitter (tokens/s) | 28.85 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .189437 | 485.65 | 78.23 | 178 token(s) |
| 2 | .054113 | 73.92 | 79.07 | 293 token(s) |
| 3 | .051258 | 78.04 | 79.02 | 298 token(s) |
| Average | .0982 | 212.53 | 78.77 | 256 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 78.23 |
| Max Token Rate (tokens/s) | 79.07 |
| Jitter (tokens/s) | .84 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059208 | 388.46 | 27.20 | 173 token(s) |
| 2 | .038090 | 26.25 | 27.16 | 174 token(s) |
| 3 | .037738 | 26.50 | 27.16 | 176 token(s) |
| Average | .0450 | 147.07 | 27.17 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.16 |
| Max Token Rate (tokens/s) | 27.20 |
| Jitter (tokens/s) | .04 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059114 | 389.08 | 27.15 | 228 token(s) |
| 2 | .038043 | 26.29 | 27.16 | 174 token(s) |
| 3 | .037947 | 26.35 | 27.17 | 174 token(s) |
| Average | .0450 | 147.24 | 27.16 | 192 |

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
| 1 | .166689 | 137.98 | 5.65 | 304 token(s) |
| 2 | .021918 | 45.62 | 31.23 | 275 token(s) |
| 3 | .028412 | 35.20 | 11.00 | 314 token(s) |
| Average | .0723 | 72.93 | 15.96 | 297 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 5.65 |
| Max Token Rate (tokens/s) | 31.23 |
| Jitter (tokens/s) | 25.58 |


### fd-muse-glimmer1.5-30B

#### Model Statistics

```
NAME                             ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B:latest    db498bed2b52    2.5 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .161816 | 142.14 | 47.46 | 588 token(s) |
| 2 | .127729 | 39.15 | 48.16 | 627 token(s) |
| 3 | .125729 | 39.77 | 53.39 | 644 token(s) |
| Average | .1384 | 73.68 | 49.67 | 619 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 47.46 |
| Max Token Rate (tokens/s) | 53.39 |
| Jitter (tokens/s) | 5.93 |


### fd-muse-glimmer1.5-30B-vision

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-vision:latest    2349f14f9a3c    2.8 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .152358 | 150.96 | 56.86 | 529 token(s) |
| 2 | .125470 | 39.85 | 54.92 | 490 token(s) |
| 3 | .125507 | 39.84 | 58.88 | 605 token(s) |
| Average | .1344 | 76.88 | 56.88 | 541 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 54.92 |
| Max Token Rate (tokens/s) | 58.88 |
| Jitter (tokens/s) | 3.96 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .203857 | 466.01 | 77.13 | 140 token(s) |
| 2 | .056145 | 71.24 | 77.20 | 169 token(s) |
| 3 | .050933 | 78.53 | 78.66 | 126 token(s) |
| Average | .1036 | 205.26 | 77.66 | 145 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.13 |
| Max Token Rate (tokens/s) | 78.66 |
| Jitter (tokens/s) | 1.53 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .188123 | 504.99 | 77.58 | 154 token(s) |
| 2 | .054189 | 73.82 | 77.52 | 276 token(s) |
| 3 | .051707 | 77.36 | 79.11 | 126 token(s) |
| Average | .0980 | 218.72 | 78.07 | 185 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.52 |
| Max Token Rate (tokens/s) | 79.11 |
| Jitter (tokens/s) | 1.59 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .186553 | 509.24 | 77.55 | 131 token(s) |
| 2 | .054273 | 73.70 | 77.38 | 133 token(s) |
| 3 | .051100 | 78.28 | 77.76 | 116 token(s) |
| Average | .0973 | 220.40 | 77.56 | 126 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.38 |
| Max Token Rate (tokens/s) | 77.76 |
| Jitter (tokens/s) | .38 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .185741 | 511.46 | 78.09 | 128 token(s) |
| 2 | .053938 | 74.16 | 79.14 | 197 token(s) |
| 3 | .050891 | 78.60 | 77.35 | 220 token(s) |
| Average | .0968 | 221.40 | 78.19 | 181 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.35 |
| Max Token Rate (tokens/s) | 79.14 |
| Jitter (tokens/s) | 1.79 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067696 | 369.30 | 83.98 | 185 token(s) |
| 2 | .012442 | 80.37 | 82.27 | 190 token(s) |
| 3 | .012501 | 79.99 | 83.27 | 165 token(s) |
| Average | .0308 | 176.55 | 83.17 | 180 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.27 |
| Max Token Rate (tokens/s) | 83.98 |
| Jitter (tokens/s) | 1.71 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067784 | 368.82 | 82.36 | 185 token(s) |
| 2 | .012367 | 80.86 | 83.23 | 190 token(s) |
| 3 | .012380 | 80.78 | 83.38 | 190 token(s) |
| Average | .0308 | 176.82 | 82.99 | 188 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 82.36 |
| Max Token Rate (tokens/s) | 83.38 |
| Jitter (tokens/s) | 1.02 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068066 | 1145.95 | 91.85 | 1027 token(s) |
| 2 | .039034 | 102.47 | 92.49 | 1150 token(s) |
| 3 | .036576 | 109.36 | 91.92 | 1086 token(s) |
| Average | .0478 | 452.59 | 92.08 | 1087 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.85 |
| Max Token Rate (tokens/s) | 92.49 |
| Jitter (tokens/s) | .64 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068385 | 1140.60 | 91.76 | 641 token(s) |
| 2 | .039121 | 102.25 | 92.20 | 573 token(s) |
| 3 | .036947 | 108.26 | 92.62 | 1069 token(s) |
| Average | .0481 | 450.37 | 92.19 | 761 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.76 |
| Max Token Rate (tokens/s) | 92.62 |
| Jitter (tokens/s) | .86 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .265507 | 354.04 | 61.16 | 186 token(s) |
| 2 | .044937 | 89.01 | 62.10 | 189 token(s) |
| 3 | .042388 | 94.37 | 62.02 | 186 token(s) |
| Average | .1176 | 179.14 | 61.76 | 187 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.16 |
| Max Token Rate (tokens/s) | 62.10 |
| Jitter (tokens/s) | .94 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .177940 | 528.27 | 62.14 | 186 token(s) |
| 2 | .050090 | 79.86 | 62.05 | 189 token(s) |
| 3 | .042174 | 94.85 | 62.15 | 188 token(s) |
| Average | .0900 | 234.32 | 62.11 | 187 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 62.05 |
| Max Token Rate (tokens/s) | 62.15 |
| Jitter (tokens/s) | .10 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .699324 | 204.48 | 17.21 | 667 token(s) |
| 2 | .131931 | 30.32 | 17.30 | 148 token(s) |
| 3 | .128729 | 31.07 | 17.22 | 460 token(s) |
| Average | .3199 | 88.62 | 17.24 | 425 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.21 |
| Max Token Rate (tokens/s) | 17.30 |
| Jitter (tokens/s) | .09 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .698286 | 204.79 | 17.25 | 494 token(s) |
| 2 | .132305 | 30.23 | 17.22 | 435 token(s) |
| 3 | .128607 | 31.10 | 17.24 | 365 token(s) |
| Average | .3197 | 88.70 | 17.23 | 431 |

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
| 1 | .660316 | 63.61 | 55.56 | 481 token(s) |
| 2 | .089502 | 44.69 | 59.94 | 358 token(s) |
| 3 | .085144 | 46.98 | 58.68 | 573 token(s) |
| Average | .2783 | 51.76 | 58.06 | 470 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 55.56 |
| Max Token Rate (tokens/s) | 59.94 |
| Jitter (tokens/s) | 4.38 |


