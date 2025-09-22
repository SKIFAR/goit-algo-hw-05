# Algorithm Performance Comparison

In this study, three substring search algorithms were tested:  
- **Knuth–Morris–Pratt (KMP)**  
- **Boyer–Moore (BM)**  
- **Rabin–Karp (RK)**  

The algorithms were compared on two texts (Article 1 and Article 2). For each text, both real and artificial substrings were used. The execution time of each algorithm was measured using `timeit`.

---

### Article 1

|Pattern                          |Type                             |KMP                              |Boyer-Moore                      |Rabin-Karp                       |
|:--------------------------------|:--------------------------------|:--------------------------------|:--------------------------------|:--------------------------------|
|алгоритми                        |Real                             |0.000619                         |0.000226                         |0.001263                         |
|лінійний пошук                   |Real                             |0.000540                         |0.000216                         |0.001191                         |
|Жадібний алгоритм – метод розв...|Real                             |0.013558                         |0.001409                         |0.031655                         |
|xyz                              |Fake                             |0.015682                         |0.015784                         |0.043578                         |
|псевдо алгоритм пошуку           |Fake                             |0.019936                         |0.004180                         |0.044712                         |
|Цей вигаданий рядок не зустріч...|Fake                             |0.019819                         |0.001937                         |0.045156                         |

**Conclusion (Article 1):**  
- For both *real* and *fake* patterns, **Boyer-Moore** was consistently the fastest algorithm.  
- **KMP** performed better than Rabin-Karp but was slower than Boyer-Moore.  
- **Rabin-Karp** was the slowest across all test cases.  

---

### Article 2

|Pattern                          |Type                             |KMP                              |Boyer-Moore                      |Rabin-Karp                       |
|:--------------------------------|:--------------------------------|:--------------------------------|:--------------------------------|:--------------------------------|
|B+-дерево                        |Real                             |0.001113                         |0.000554                         |0.003068                         |
|рекомендаційні системи           |Real                             |0.004094                         |0.000991                         |0.008962                         |
|Створена програмна імітаційна ...|Real                             |0.016572                         |0.001697                         |0.040798                         |
|qwerty                           |Fake                             |0.023494                         |0.011071                         |0.060625                         |
|нескінченний графовий список     |Fake                             |0.029635                         |0.004727                         |0.063105                         |
|Цей рядок повністю вигаданий і...|Fake                             |0.027894                         |0.003117                         |0.064538                         |

**Conclusion (Article 2):**  
- **Boyer-Moore** again outperformed both KMP and Rabin-Karp in nearly every case.  
- **KMP** was slower than Boyer-Moore but remained consistently faster than Rabin-Karp.  
- **Rabin-Karp** demonstrated the worst performance, especially with longer or fake patterns.  

---

## Overall Conclusion

- Across both articles, **Boyer-Moore is the fastest algorithm overall**, significantly outperforming KMP and Rabin-Karp.  
- **KMP** shows decent performance but cannot compete with Boyer-Moore in speed.  
- **Rabin-Karp** is the least efficient and consistently the slowest.  

**Final Insight:** For large-scale text searching tasks, especially with diverse and complex patterns, **Boyer-Moore** is the recommended algorithm due to its superior efficiency.  