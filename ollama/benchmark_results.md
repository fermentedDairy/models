# Ollama Model Benchmark Results
Date: Sun Dec 20 12:02:22 UTC 2026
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
| 1 | .221227 | 415.86 | 66.98 | 390 token(s) |
| 2 | .050042 | 79.93 | 77.20 | 233 token(s) |
| 3 | .046405 | 86.20 | 77.72 | 149 token(s) |
| Average | .1058 | 193.99 | 73.96 | 257 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 66.98 |
| Max Token Rate (tokens/s) | 77.72 |
| Jitter (tokens/s) | 10.74 |


### fd-agents-A1-35B-vision

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-agents-A1-35B-vision:latest    2c143259d938    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .183487 | 501.40 | 77.42 | 372 token(s) |
| 2 | .053424 | 74.87 | 79.08 | 270 token(s) |
| 3 | .051151 | 78.20 | 79.00 | 278 token(s) |
| Average | .0960 | 218.15 | 78.50 | 306 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.42 |
| Max Token Rate (tokens/s) | 79.08 |
| Jitter (tokens/s) | 1.66 |


### fd-devstral-small-2-24b

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b:latest    6c794460d289    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059248 | 388.20 | 27.15 | 174 token(s) |
| 2 | .037946 | 26.35 | 27.14 | 175 token(s) |
| 3 | .037969 | 26.34 | 27.14 | 174 token(s) |
| Average | .0450 | 146.96 | 27.14 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.14 |
| Max Token Rate (tokens/s) | 27.15 |
| Jitter (tokens/s) | .01 |


### fd-devstral-small-2-24b-vision

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-devstral-small-2-24b-vision:latest    738dce01ba0b    20 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .059364 | 387.44 | 27.17 | 174 token(s) |
| 2 | .037836 | 26.43 | 27.16 | 174 token(s) |
| 3 | .037838 | 26.43 | 27.13 | 174 token(s) |
| Average | .0450 | 146.76 | 27.15 | 174 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 27.13 |
| Max Token Rate (tokens/s) | 27.17 |
| Jitter (tokens/s) | .04 |


### fd-gpt-oss-20b

#### Model Statistics

```
NAME                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-gpt-oss-20b:latest    e98cecbb2528    11 GB    100% GPU     65536      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .242221 | 94.95 | 65.85 | 293 token(s) |
| 2 | .019272 | 51.89 | 66.44 | 263 token(s) |
| 3 | .016875 | 59.26 | 66.22 | 258 token(s) |
| Average | .0927 | 68.70 | 66.17 | 271 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 65.85 |
| Max Token Rate (tokens/s) | 66.44 |
| Jitter (tokens/s) | .59 |


### fd-muse-glimmer1.5-30B

#### Model Statistics

```
NAME                             ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B:latest    b70b0bf37dea    15 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .147705 | 155.72 | 25.24 | 599 token(s) |
| 2 | .123730 | 40.41 | 25.23 | 731 token(s) |
| 3 | .120062 | 41.65 | 25.23 | 746 token(s) |
| Average | .1304 | 79.26 | 25.23 | 692 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 25.23 |
| Max Token Rate (tokens/s) | 25.24 |
| Jitter (tokens/s) | .01 |


### fd-muse-glimmer1.5-30B-vision

#### Model Statistics

```
NAME                                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-muse-glimmer1.5-30B-vision:latest    f3eaacd94f36    2.8 GB    100% GPU     131072     llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .152954 | 150.37 | 55.36 | 653 token(s) |
| 2 | .125441 | 39.86 | 56.15 | 612 token(s) |
| 3 | .125867 | 39.72 | 53.00 | 645 token(s) |
| Average | .1347 | 76.65 | 54.83 | 636 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 53.00 |
| Max Token Rate (tokens/s) | 56.15 |
| Jitter (tokens/s) | 3.15 |


### fd-ornith1.5-35b-bigC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-bigC:latest    a9a99691a8ce    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192457 | 493.62 | 77.54 | 147 token(s) |
| 2 | .055931 | 71.52 | 77.46 | 128 token(s) |
| 3 | .051119 | 78.25 | 77.51 | 135 token(s) |
| Average | .0998 | 214.46 | 77.50 | 136 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.46 |
| Max Token Rate (tokens/s) | 77.54 |
| Jitter (tokens/s) | .08 |


### fd-ornith1.5-35b-smallC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-smallC:latest    9316caa027ce    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .186281 | 509.98 | 79.29 | 132 token(s) |
| 2 | .056067 | 71.34 | 79.09 | 171 token(s) |
| 3 | .050795 | 78.75 | 79.06 | 207 token(s) |
| Average | .0977 | 220.02 | 79.14 | 170 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 79.06 |
| Max Token Rate (tokens/s) | 79.29 |
| Jitter (tokens/s) | .23 |


### fd-ornith1.5-35b-vision-bigC

#### Model Statistics

```
NAME                                   ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-bigC:latest    a94a205d691f    22 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .190104 | 499.73 | 77.43 | 208 token(s) |
| 2 | .057518 | 69.54 | 79.16 | 149 token(s) |
| 3 | .050924 | 78.55 | 78.77 | 119 token(s) |
| Average | .0995 | 215.94 | 78.45 | 158 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.43 |
| Max Token Rate (tokens/s) | 79.16 |
| Jitter (tokens/s) | 1.73 |


### fd-ornith1.5-35b-vision-smallC

#### Model Statistics

```
NAME                                     ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-ornith1.5-35b-vision-smallC:latest    8378dfa2f13e    21 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .192387 | 493.80 | 79.29 | 123 token(s) |
| 2 | .053208 | 75.18 | 77.47 | 151 token(s) |
| 3 | .050908 | 78.57 | 77.26 | 215 token(s) |
| Average | .0988 | 215.85 | 78.00 | 163 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 77.26 |
| Max Token Rate (tokens/s) | 79.29 |
| Jitter (tokens/s) | 2.03 |


### fd-qwen3-coder-30b-bigC

#### Model Statistics

```
NAME                              ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-bigC:latest    a3e97e392925    22 GB    100% GPU     81920      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067773 | 368.88 | 81.97 | 175 token(s) |
| 2 | .013855 | 72.18 | 81.37 | 185 token(s) |
| 3 | .012482 | 80.12 | 81.21 | 190 token(s) |
| Average | .0313 | 173.72 | 81.51 | 183 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 81.21 |
| Max Token Rate (tokens/s) | 81.97 |
| Jitter (tokens/s) | .76 |


### fd-qwen3-coder-30b-smallC

#### Model Statistics

```
NAME                                ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3-coder-30b-smallC:latest    fa22b9773a86    20 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067872 | 368.34 | 82.59 | 179 token(s) |
| 2 | .012447 | 80.34 | 81.45 | 185 token(s) |
| 3 | .012461 | 80.25 | 81.40 | 190 token(s) |
| Average | .0309 | 176.31 | 81.81 | 184 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 81.40 |
| Max Token Rate (tokens/s) | 82.59 |
| Jitter (tokens/s) | 1.19 |


### fd-qwen3.5-4b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b:latest    c1213f70827f    3.3 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .067807 | 1150.32 | 91.92 | 1175 token(s) |
| 2 | .038906 | 102.81 | 91.45 | 1873 token(s) |
| 3 | .036633 | 109.19 | 92.07 | 611 token(s) |
| Average | .0477 | 454.10 | 91.81 | 1219 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.45 |
| Max Token Rate (tokens/s) | 92.07 |
| Jitter (tokens/s) | .62 |


### fd-qwen3.5-4b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-4b-vision:latest    a88d03d056df    3.5 GB    100% GPU     16384      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .068054 | 1146.15 | 92.51 | 890 token(s) |
| 2 | .038746 | 103.24 | 92.01 | 925 token(s) |
| 3 | .036654 | 109.13 | 91.56 | 749 token(s) |
| Average | .0478 | 452.84 | 92.02 | 854 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 91.56 |
| Max Token Rate (tokens/s) | 92.51 |
| Jitter (tokens/s) | .95 |


### fd-qwen3.5-9b

#### Model Statistics

```
NAME                    ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b:latest    d5a2ba6821ae    6.0 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .606241 | 155.05 | 62.15 | 192 token(s) |
| 2 | .049943 | 80.09 | 62.12 | 186 token(s) |
| 3 | .042179 | 94.83 | 61.85 | 191 token(s) |
| Average | .2327 | 109.99 | 62.04 | 189 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.85 |
| Max Token Rate (tokens/s) | 62.15 |
| Jitter (tokens/s) | .30 |


### fd-qwen3.5-9b-vision

#### Model Statistics

```
NAME                           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.5-9b-vision:latest    9a0bbe1f1a4b    6.3 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .225007 | 417.76 | 62.00 | 186 token(s) |
| 2 | .044595 | 89.70 | 62.18 | 178 token(s) |
| 3 | .042201 | 94.78 | 61.90 | 230 token(s) |
| Average | .1039 | 200.74 | 62.02 | 198 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 61.90 |
| Max Token Rate (tokens/s) | 62.18 |
| Jitter (tokens/s) | .28 |


### fd-qwen3.8-27b-bigC

#### Model Statistics

```
NAME                          ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-bigC:latest    2b02f6aeb6eb    19 GB    100% GPU     98304      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .739576 | 193.35 | 15.21 | 355 token(s) |
| 2 | .132268 | 30.24 | 17.24 | 360 token(s) |
| 3 | .128662 | 31.09 | 17.22 | 631 token(s) |
| Average | .3335 | 84.89 | 16.55 | 448 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 15.21 |
| Max Token Rate (tokens/s) | 17.24 |
| Jitter (tokens/s) | 2.03 |


### fd-qwen3.8-27b-smallC

#### Model Statistics

```
NAME                            ID              SIZE     PROCESSOR    CONTEXT    RUNNER      UNTIL   
fd-qwen3.8-27b-smallC:latest    60bc0eac65ce    17 GB    100% GPU     32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | .701349 | 203.89 | 17.22 | 534 token(s) |
| 2 | .132943 | 30.09 | 17.20 | 830 token(s) |
| 3 | .129101 | 30.98 | 17.22 | 593 token(s) |
| Average | .3211 | 88.32 | 17.21 | 652 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 17.20 |
| Max Token Rate (tokens/s) | 17.22 |
| Jitter (tokens/s) | .02 |


### fd-qwen4-35b

#### Model Statistics

```
NAME                   ID              SIZE     PROCESSOR          CONTEXT    RUNNER      UNTIL   
fd-qwen4-35b:latest    9625f001fcb4    36 GB    39%/61% CPU/GPU    32768      llamacpp    Forever    
```

| Run | Prompt Eval Time (s) | Prompt Eval Rate (tokens/s) | Eval Rate (tokens/s) | Total Tokens (tokens) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 1.573297 | 26.70 | 47.45 | 489 token(s) |
| 2 | .099023 | 40.39 | 59.79 | 428 token(s) |
| 3 | .084700 | 47.23 | 60.41 | 328 token(s) |
| Average | .5856 | 38.10 | 55.88 | 415 |

#### Performance Metrics
| Metric | Value |
| :--- | :--- |
| Min Token Rate (tokens/s) | 47.45 |
| Max Token Rate (tokens/s) | 60.41 |
| Jitter (tokens/s) | 12.96 |


