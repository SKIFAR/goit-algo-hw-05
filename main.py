from typing import Callable
from timeit import timeit

import requests

url_article1 = "https://drive.usercontent.google.com/u/0/uc?id=18_R5vEQ3eDuy2VdV3K5Lu-R-B-adxXZh&export=download"
url_article2 = "https://drive.usercontent.google.com/u/0/uc?id=18BfXyQcmuinEI_8KDSnQm4bLx6yIFS_w&export=download"
r1 = requests.get(url_article1)
r2 = requests.get(url_article2)
article1 = r1.text
article2 = r2.text

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1

def build_shift_table(pattern):
  table = {}
  length = len(pattern)
  for index, char in enumerate(pattern[:-1]):
    table[char] = length - index - 1
  table.setdefault(pattern[-1], length)
  return table

def boyer_moore_search(text, pattern):
  shift_table = build_shift_table(pattern)
  i = 0
  
  while i <= len(text) - len(pattern):
    j = len(pattern) - 1
    while j >= 0 and text[i + j] == pattern[j]:
      j -= 1
    if j < 0:
      return i
    
    i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
  
  return -1

def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    substring_length = len(substring)
    main_string_length = len(main_string)
    
    base = 256 
    modulus = 101  
    
    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)
    
    h_multiplier = pow(base, substring_length - 1) % modulus
    
    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1

def measure_execution_time(func: Callable, main_text: str, pattern: str) -> float:
    return timeit(lambda: func(main_text, pattern), number = 10)

search_functions = [kmp_search, boyer_moore_search, rabin_karp_search]
article1_real_patterns = ["алгоритми", "лінійний пошук", "Жадібний алгоритм – метод розв'язання оптимізаційних задач, заснований на тому, що процес прийняття рішення можна розбити на елементарні кроки"]
article1_fake_patterns = ["xyz", "псевдо алгоритм пошуку", "Цей вигаданий рядок не зустрічається в даній статті і створений лише для тестування алгоритмів"]
article2_real_patterns = ["B+-дерево", "рекомендаційні системи", "Створена програмна імітаційна модель рекомендаційної системи для проведення експериментів працює за наступним принципом"]
article2_fake_patterns = ["qwerty", "нескінченний графовий список", "Цей рядок повністю вигаданий і у статті точно не зустрічається, він потрібен лише для перевірки алгоритмів пошуку"]

def run_experiments():
    cases = [
        ("Article 1", article1, article1_real_patterns, article1_fake_patterns),
        ("Article 2", article2, article2_real_patterns, article2_fake_patterns),
    ]
    
    results = { "Article 1": [], "Article 2": [] }
    
    for article_name, text, real_patterns, fake_patterns in cases:
        for pattern_type, patterns in [("Real", real_patterns), ("Fake", fake_patterns)]:
            for pattern in patterns:
                row = {
                    "Pattern": pattern,
                    "Type": pattern_type,
                }
                for func in search_functions:
                    exec_time = measure_execution_time(func, text, pattern)
                    row[func.__name__] = exec_time
                results[article_name].append(row)
    return results
    
def print_markdown_tables(results):
    for article_name, rows in results.items():
        print(f"\n### {article_name}\n")
        columns = ["Pattern", "Type", "KMP", "Boyer-Moore", "Rabin-Karp"]
        print("|" + "|".join(f"{col:<33}" for col in columns) + "|")
        print("|" + "|".join(":" + "-"*32 for _ in columns) + "|")
        
        for row in rows:
            print(
                f"|{(row['Pattern'][:30] + '...' if len(row['Pattern']) > 32 else row['Pattern']):<33}"
                f"|{row['Type']:<33}"
                f"|{row['kmp_search']:<33.6f}"
                f"|{row['boyer_moore_search']:<33.6f}"
                f"|{row['rabin_karp_search']:<33.6f}|"
            )

def main():
    results = run_experiments()
    print_markdown_tables(results)

if __name__ == "__main__":
    main()
