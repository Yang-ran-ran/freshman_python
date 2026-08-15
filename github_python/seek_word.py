import jieba
from collections import Counter
import re


def read_bailuyuan(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        with open(file_path, 'r', encoding='gbk') as f:
            return f.read()


def count_target_words(text):

    all_words = jieba.cut(text)

    filtered_words = []
    chinese_pattern = re.compile(r'^[\u4e00-\u9fa5]+$')
    for word in all_words:
        if len(word) > 2 and chinese_pattern.match(word):
            filtered_words.append(word)

    if not filtered_words:
        return None, 0
    word_counter = Counter(filtered_words)

    max_freq = max(word_counter.values())  # 最大频率

    high_freq_words = [word for word, freq in word_counter.items() if freq == max_freq]

    high_freq_words_sorted = sorted(high_freq_words)
    target_word = high_freq_words_sorted[-1]

    return target_word, max_freq


if __name__ == "__main__":

    file_path = "F:\\Python\\Python代码\\github_python\\白鹿原.txt"
    text_content = read_bailuyuan(file_path)
    result_word, result_freq = count_target_words(text_content)

    if result_word:
        print(f"《白鹿原》中长度>2且出现频率最高的词：")
        print(f"词：{result_word}，出现次数：{result_freq}")
    else:
        print("未找到符合条件（长度>2且纯中文）的词")