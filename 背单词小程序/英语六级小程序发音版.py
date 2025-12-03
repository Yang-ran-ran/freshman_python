import os
import json
import random
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import sys
import requests
import threading
import pygame
import pyttsx3
from io import BytesIO


class WordRecorder:
    def __init__(self):
        # 获取程序所在目录的绝对路径
        if getattr(sys, 'frozen', False):
            # 如果是打包后的可执行文件
            self.program_dir = os.path.dirname(sys.executable)
        else:
            # 如果是Python脚本
            self.program_dir = os.path.dirname(os.path.abspath(__file__))

        # 在程序目录下创建存档文件夹
        self.base_path = os.path.join(self.program_dir, "word_archives")
        self.ensure_directory_exists()
        self.current_archive = None
        self.words = []

        # 初始化文本转语音引擎
        self.init_tts_engine()

    def init_tts_engine(self):
        """初始化文本转语音引擎"""
        try:
            self.tts_engine = pyttsx3.init()
            # 设置语速（范围通常是50-200，默认是200）
            self.tts_engine.setProperty('rate', 150)
            # 设置音量（0.0到1.0）
            self.tts_engine.setProperty('volume', 0.9)

            # 获取可用的语音列表
            voices = self.tts_engine.getProperty('voices')
            # 尝试设置英语语音（如果可用）
            for voice in voices:
                if 'english' in voice.name.lower() or 'en_us' in voice.name.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
        except Exception as e:
            print(f"初始化TTS引擎失败: {e}")
            self.tts_engine = None

    def ensure_directory_exists(self):
        """确保存储目录存在"""
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)

    def list_archives(self):
        """列出所有存档文件"""
        archives = []
        if os.path.exists(self.base_path):
            for file in os.listdir(self.base_path):
                if file.endswith('.json'):
                    archives.append(file[:-5])  # 去掉.json扩展名
        return archives

    def create_archive(self, archive_name):
        """创建新的存档"""
        if not archive_name:
            return False, "存档名称不能为空！"

        # 清理存档名称，移除非法字符
        archive_name = self.sanitize_filename(archive_name)

        if not archive_name.endswith('.json'):
            archive_name += '.json'

        archive_path = os.path.join(self.base_path, archive_name)

        if os.path.exists(archive_path):
            return False, f"存档 '{archive_name[:-5]}' 已存在！"

        # 创建空的存档
        try:
            with open(archive_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

            self.current_archive = archive_name[:-5]
            self.words = []
            return True, f"已创建新存档: {archive_name[:-5]}"
        except Exception as e:
            return False, f"创建存档失败: {e}"

    def sanitize_filename(self, filename):
        """清理文件名，移除非法字符"""
        # Windows文件名非法字符
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        return filename

    def load_archive(self, archive_name):
        """加载存档"""
        if not archive_name.endswith('.json'):
            archive_name += '.json'

        archive_path = os.path.join(self.base_path, archive_name)

        if not os.path.exists(archive_path):
            return False, f"存档 '{archive_name[:-5]}' 不存在！"

        try:
            with open(archive_path, 'r', encoding='utf-8') as f:
                self.words = json.load(f)
            self.current_archive = archive_name[:-5]
            return True, f"已加载存档: {self.current_archive}，共 {len(self.words)} 个单词"
        except Exception as e:
            return False, f"加载存档失败: {e}"

    def auto_save_archive(self):
        """自动保存当前存档"""
        if not self.current_archive:
            return False, "没有已加载的存档！"

        archive_path = os.path.join(self.base_path, self.current_archive + '.json')

        try:
            with open(archive_path, 'w', encoding='utf-8') as f:
                json.dump(self.words, f, ensure_ascii=False, indent=2)
            return True, "自动保存成功"
        except Exception as e:
            return False, f"自动保存失败: {e}"

    def save_archive(self):
        """手动保存当前存档"""
        if not self.current_archive:
            return False, "没有已加载的存档！"

        archive_path = os.path.join(self.base_path, self.current_archive + '.json')

        try:
            with open(archive_path, 'w', encoding='utf-8') as f:
                json.dump(self.words, f, ensure_ascii=False, indent=2)
            return True, f"存档已保存: {self.current_archive}"
        except Exception as e:
            return False, f"保存存档失败: {e}"

    def find_word_index(self, word):
        """查找单词的索引（不区分大小写）"""
        for i, w in enumerate(self.words):
            if w['word'].lower() == word.lower():
                return i
        return -1

    def get_word_pronunciation(self, word):
        """从Free Dictionary API获取单词发音信息[citation:1][citation:9]"""
        try:
            # 使用Free Dictionary API获取单词信息[citation:1]
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()

                # 提取发音信息
                pronunciation_info = {
                    'phonetic': '',
                    'audio_url': '',
                    'phonetics': []
                }

                # 获取第一个词条
                entry = data[0] if data else {}

                # 提取音标
                if 'phonetic' in entry:
                    pronunciation_info['phonetic'] = entry['phonetic']

                # 提取发音信息数组
                if 'phonetics' in entry:
                    pronunciation_info['phonetics'] = entry['phonetics']

                    # 查找有音频链接的发音
                    for phonetic in entry['phonetics']:
                        if 'audio' in phonetic and phonetic['audio']:
                            pronunciation_info['audio_url'] = phonetic['audio']
                            if not pronunciation_info['phonetic'] and 'text' in phonetic:
                                pronunciation_info['phonetic'] = phonetic['text']
                            break

                return True, pronunciation_info
            else:
                return False, f"API返回错误: {response.status_code}"

        except requests.exceptions.Timeout:
            return False, "查询超时，请检查网络连接"
        except requests.exceptions.RequestException as e:
            return False, f"网络错误: {e}"
        except Exception as e:
            return False, f"获取发音失败: {e}"

    def add_word(self, word, meaning, example="", notes=""):
        """添加单词到当前存档，并自动获取发音"""
        if not self.current_archive:
            return False, "请先创建或加载一个存档！"

        # 检查单词是否已存在（不区分大小写）
        if self.find_word_index(word) >= 0:
            return False, f"单词 '{word}' 已存在！"

        # 获取单词发音信息
        pronunciation_info = {}
        pronunciation_success, pronunciation_message = self.get_word_pronunciation(word)

        if pronunciation_success:
            pronunciation_info = pronunciation_message
            pronunciation_status = "已获取发音"
        else:
            pronunciation_status = f"未获取发音: {pronunciation_message}"

        # 添加新单词
        new_word = {
            'word': word,
            'meaning': meaning,
            'example': example,
            'notes': notes,
            'added_date': datetime.now().strftime("%Y-%m-%d"),
            'review_count': 0,
            'last_reviewed': None,
            'mastery_level': 0,  # 掌握程度 0-5
            'pronunciation': pronunciation_info,  # 发音信息
            'pronunciation_status': pronunciation_status
        }

        self.words.append(new_word)

        # 自动保存
        auto_save_success, auto_save_message = self.auto_save_archive()

        if auto_save_success:
            return True, f"已添加单词: {word} - {meaning} ({pronunciation_status})"
        else:
            return True, f"已添加单词: {word} - {meaning} ({pronunciation_status}) (但自动保存失败: {auto_save_message})"

    def update_word_pronunciation(self, word):
        """更新单词的发音信息"""
        word_index = self.find_word_index(word)
        if word_index < 0:
            return False, f"未找到单词: {word}"

        # 获取单词发音信息
        pronunciation_success, pronunciation_result = self.get_word_pronunciation(word)

        if pronunciation_success:
            self.words[word_index]['pronunciation'] = pronunciation_result
            self.words[word_index]['pronunciation_status'] = "已更新发音"

            # 自动保存
            auto_save_success, auto_save_message = self.auto_save_archive()

            if auto_save_success:
                return True, f"已更新单词 '{word}' 的发音信息"
            else:
                return True, f"已更新单词 '{word}' 的发音信息 (但自动保存失败: {auto_save_message})"
        else:
            return False, f"无法获取单词 '{word}' 的发音: {pronunciation_result}"

    def speak_word(self, word):
        """朗读单词[citation:5][citation:10]"""
        if not hasattr(self, 'tts_engine') or self.tts_engine is None:
            try:
                self.init_tts_engine()
            except:
                return False, "无法初始化语音引擎"

        try:
            # 使用pyttsx3朗读单词
            self.tts_engine.say(word)
            self.tts_engine.runAndWait()
            return True, f"正在朗读: {word}"
        except Exception as e:
            return False, f"朗读失败: {e}"

    def play_audio_pronunciation(self, word):
        """播放在线音频发音"""
        word_index = self.find_word_index(word)
        if word_index < 0:
            return False, f"未找到单词: {word}"

        pronunciation_info = self.words[word_index].get('pronunciation', {})
        audio_url = pronunciation_info.get('audio_url', '')

        if not audio_url:
            return False, "该单词没有在线音频发音"

        try:
            # 初始化pygame mixer
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            # 下载音频文件
            response = requests.get(audio_url, timeout=10)
            if response.status_code == 200:
                # 创建临时音频文件
                audio_data = BytesIO(response.content)

                # 尝试加载并播放音频
                try:
                    pygame.mixer.music.load(audio_data)
                    pygame.mixer.music.play()

                    # 等待音频播放完成
                    while pygame.mixer.music.get_busy():
                        pygame.time.Clock().tick(10)

                    return True, f"正在播放 {word} 的发音"
                except Exception as e:
                    # 如果pygame无法播放，尝试使用TTS
                    return self.speak_word(word)
            else:
                return False, "无法下载音频文件"

        except Exception as e:
            return False, f"播放音频失败: {e}"

    def delete_word(self, word):
        """从当前存档删除单词"""
        if not self.current_archive:
            return False, "请先创建或加载一个存档！"

        word_index = self.find_word_index(word)
        if word_index >= 0:
            deleted_word = self.words[word_index]['word']
            del self.words[word_index]

            # 自动保存
            auto_save_success, auto_save_message = self.auto_save_archive()
            if auto_save_success:
                return True, f"已删除单词: {deleted_word} (已自动保存)"
            else:
                return True, f"已删除单词: {deleted_word} (但自动保存失败: {auto_save_message})"

        return False, f"未找到单词: {word}"

    def update_word(self, old_word, new_word, new_meaning, new_example="", new_notes=""):
        """更新单词信息"""
        if not self.current_archive:
            return False, "请先创建或加载一个存档！"

        word_index = self.find_word_index(old_word)
        if word_index < 0:
            return False, f"未找到单词: {old_word}"

        # 如果单词被修改，检查新单词是否与其他单词重复（排除自身）
        if old_word.lower() != new_word.lower():
            other_index = self.find_word_index(new_word)
            if other_index >= 0 and other_index != word_index:
                return False, f"单词 '{new_word}' 已存在！"

        # 如果单词改变了，重新获取发音
        if old_word.lower() != new_word.lower():
            pronunciation_success, pronunciation_result = self.get_word_pronunciation(new_word)
            if pronunciation_success:
                self.words[word_index]['pronunciation'] = pronunciation_result
                self.words[word_index]['pronunciation_status'] = "已更新发音"
            else:
                self.words[word_index]['pronunciation_status'] = f"发音获取失败: {pronunciation_result}"

        # 更新单词信息
        self.words[word_index]['word'] = new_word
        self.words[word_index]['meaning'] = new_meaning
        self.words[word_index]['example'] = new_example
        self.words[word_index]['notes'] = new_notes

        # 自动保存
        auto_save_success, auto_save_message = self.auto_save_archive()
        if auto_save_success:
            return True, f"已更新单词: {old_word} → {new_word} (已自动保存)"
        else:
            return True, f"已更新单词: {old_word} → {new_word} (但自动保存失败: {auto_save_message})"

    def get_word_stats(self):
        """获取单词统计信息"""
        if not self.words:
            return {"total": 0, "mastered": 0, "learning": 0}

        mastered = sum(1 for w in self.words if w['mastery_level'] >= 4)
        learning = sum(1 for w in self.words if 0 < w['mastery_level'] < 4)

        return {
            "total": len(self.words),
            "mastered": mastered,
            "learning": learning
        }

    def export_archive(self, export_path):
        """导出存档到指定路径"""
        if not self.current_archive:
            return False, "没有已加载的存档！"

        archive_path = os.path.join(self.base_path, self.current_archive + '.json')

        try:
            # 读取存档内容
            with open(archive_path, 'r', encoding='utf-8') as f:
                archive_data = json.load(f)

            # 写入到导出路径
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(archive_data, f, ensure_ascii=False, indent=2)

            return True, f"存档已导出到: {export_path}"
        except Exception as e:
            return False, f"导出存档失败: {e}"

    def import_archive(self, import_path, archive_name=None):
        """从指定路径导入存档"""
        try:
            # 读取导入的存档
            with open(import_path, 'r', encoding='utf-8') as f:
                imported_data = json.load(f)

            # 如果没有指定存档名，使用导入文件的名称
            if not archive_name:
                archive_name = os.path.basename(import_path)
                if archive_name.endswith('.json'):
                    archive_name = archive_name[:-5]

            # 清理存档名称
            archive_name = self.sanitize_filename(archive_name)
            archive_name_with_ext = archive_name + '.json'
            archive_path = os.path.join(self.base_path, archive_name_with_ext)

            # 检查是否已存在同名存档
            if os.path.exists(archive_path):
                return False, f"存档 '{archive_name}' 已存在！"

            # 保存导入的存档
            with open(archive_path, 'w', encoding='utf-8') as f:
                json.dump(imported_data, f, ensure_ascii=False, indent=2)

            return True, f"存档 '{archive_name}' 已成功导入！"
        except Exception as e:
            return False, f"导入存档失败: {e}"

    def merge_archives(self, target_archive_name, source_archives, skip_duplicates=True):
        """合并多个存档到一个存档中"""
        try:
            # 读取目标存档内容
            target_path = os.path.join(self.base_path, target_archive_name + '.json')
            with open(target_path, 'r', encoding='utf-8') as f:
                target_words = json.load(f)

            merged_words = target_words.copy()
            total_added = 0
            total_skipped = 0

            # 处理每个源存档
            for source_archive in source_archives:
                source_path = os.path.join(self.base_path, source_archive + '.json')
                if os.path.exists(source_path):
                    with open(source_path, 'r', encoding='utf-8') as f:
                        source_words = json.load(f)

                    for word in source_words:
                        # 检查是否重复
                        is_duplicate = False
                        if skip_duplicates:
                            for existing_word in merged_words:
                                if existing_word['word'].lower() == word['word'].lower():
                                    is_duplicate = True
                                    total_skipped += 1
                                    break

                        if not is_duplicate:
                            merged_words.append(word)
                            total_added += 1

            # 保存合并后的存档
            with open(target_path, 'w', encoding='utf-8') as f:
                json.dump(merged_words, f, ensure_ascii=False, indent=2)

            return True, f"合并完成！添加了 {total_added} 个单词，跳过了 {total_skipped} 个重复单词"

        except Exception as e:
            return False, f"合并存档失败: {e}"


class WordGames:
    def __init__(self, words, game_mode='random', recorder=None):
        self.words = words
        self.game_mode = game_mode  # 'random' 或 'sequential'
        self.current_index = 0  # 顺序模式下的当前索引
        self.streak = 0  # 连续答对次数
        self.score = 0  # 游戏得分
        self.current_game = None
        self.recorder = recorder  # 用于自动保存

    def get_game_words(self, count=5):
        """获取用于游戏的单词"""
        if not self.words:
            return []

        if self.game_mode == 'sequential':
            # 顺序模式：按添加顺序获取单词
            result = []
            for i in range(count):
                if self.current_index >= len(self.words):
                    self.current_index = 0  # 循环到开头
                result.append(self.words[self.current_index])
                self.current_index += 1
            return result
        else:
            # 随机模式：优先选择掌握程度低的单词
            words_with_weight = []
            for w in self.words:
                # 掌握程度越低，权重越高（越容易被选中）
                weight = 6 - w['mastery_level'] if w['mastery_level'] < 5 else 1
                words_with_weight.extend([w] * weight)

            return random.sample(words_with_weight, min(count, len(words_with_weight)))

    def spelling_game_question(self):
        """拼写游戏：生成题目"""
        words = self.get_game_words(1)
        if not words:
            return None

        word = words[0]
        self.current_game = {"type": "spelling", "word": word}

        # 显示音标信息
        phonetic_text = ""
        pronunciation = word.get('pronunciation', {})
        if pronunciation and pronunciation.get('phonetic'):
            phonetic_text = f"\n音标: {pronunciation['phonetic']}"
        elif pronunciation and pronunciation.get('phonetics'):
            for phonetic in pronunciation['phonetics']:
                if phonetic.get('text'):
                    phonetic_text = f"\n音标: {phonetic['text']}"
                    break

        question = f"单词释义: {word['meaning']}{phonetic_text}"
        if word['example']:
            question += f"\n例句提示: {word['example'].replace(word['word'], '_____')}"

        return question

    def check_spelling_answer(self, user_answer):
        """检查拼写游戏答案"""
        if not self.current_game or self.current_game["type"] != "spelling":
            return False, "没有正在进行的游戏"

        word = self.current_game["word"]
        correct = user_answer.lower() == word['word'].lower()

        if correct:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] < 5:
                word['mastery_level'] += 1
            self.streak += 1
            self.score += 10 * self.streak

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return True, f"正确！\n单词: {word['word']}\n连续答对: {self.streak}次 | 总分: {self.score}"
        else:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] > 0:
                word['mastery_level'] -= 1
            self.streak = 0

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return False, f"错误！正确答案是: {word['word']}"

    def meaning_game_question(self):
        """释义选择游戏：生成题目"""
        if len(self.words) < 4:
            return None

        if self.game_mode == 'sequential':
            # 顺序模式：从当前索引获取一个目标单词
            if self.current_index >= len(self.words):
                self.current_index = 0

            target_word = self.words[self.current_index]
            self.current_index += 1

            # 获取3个其他单词作为错误选项（排除目标单词）
            other_words = [w for w in self.words if w['word'] != target_word['word']]
            if len(other_words) < 3:
                # 如果不够3个，补充一些随机单词
                while len(other_words) < 3:
                    other_words.append(random.choice(self.words))

            wrong_options = random.sample(other_words, 3)
        else:
            # 随机模式：随机选择目标单词
            target_word = random.choice(self.words)
            # 随机选择3个错误选项
            wrong_options = random.sample([w for w in self.words if w['word'] != target_word['word']], 3)

        options = wrong_options + [target_word]
        random.shuffle(options)

        self.current_game = {
            "type": "meaning",
            "word": target_word,
            "options": options,
            "correct_index": options.index(target_word)
        }

        # 显示音标信息
        phonetic_text = ""
        pronunciation = target_word.get('pronunciation', {})
        if pronunciation and pronunciation.get('phonetic'):
            phonetic_text = f"\n音标: {pronunciation['phonetic']}"
        elif pronunciation and pronunciation.get('phonetics'):
            for phonetic in pronunciation['phonetics']:
                if phonetic.get('text'):
                    phonetic_text = f"\n音标: {phonetic['text']}"
                    break

        question = f"单词: {target_word['word']}{phonetic_text}"
        if target_word['example']:
            question += f"\n例句: {target_word['example']}"

        return question, options

    def check_meaning_answer(self, choice_index):
        """检查释义选择游戏答案"""
        if not self.current_game or self.current_game["type"] != "meaning":
            return False, "没有正在进行的游戏"

        game = self.current_game
        word = game["word"]

        if choice_index == game["correct_index"]:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] < 5:
                word['mastery_level'] += 1
            self.streak += 1
            self.score += 5 * self.streak

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return True, f"正确！\n连续答对: {self.streak}次 | 总分: {self.score}"
        else:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] > 0:
                word['mastery_level'] -= 1
            self.streak = 0

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return False, f"错误！正确答案是: {word['meaning']}"

    def fill_blank_game_question(self):
        """填空游戏：生成题目"""
        # 选择有例句的单词
        words_with_examples = [w for w in self.words if w['example'] and w['word'] in w['example']]

        if not words_with_examples:
            return None

        if self.game_mode == 'sequential':
            # 顺序模式：查找下一个有例句的单词
            found = False
            start_index = self.current_index

            while not found:
                if self.current_index >= len(self.words):
                    self.current_index = 0

                if self.current_index == start_index - 1:
                    # 已经循环了一圈，说明没有有例句的单词
                    return None

                current_word = self.words[self.current_index]
                if current_word['example'] and current_word['word'] in current_word['example']:
                    word = current_word
                    found = True

                self.current_index += 1
                if self.current_index >= len(self.words):
                    self.current_index = 0
        else:
            # 随机模式：随机选择单词
            word = random.choice(words_with_examples)

        blank_example = word['example'].replace(word['word'], "_____")

        self.current_game = {"type": "fill_blank", "word": word}

        # 显示音标信息
        phonetic_text = ""
        pronunciation = word.get('pronunciation', {})
        if pronunciation and pronunciation.get('phonetic'):
            phonetic_text = f"\n音标: {pronunciation['phonetic']}"
        elif pronunciation and pronunciation.get('phonetics'):
            for phonetic in pronunciation['phonetics']:
                if phonetic.get('text'):
                    phonetic_text = f"\n音标: {phonetic['text']}"
                    break

        question = f"请补全例句中的空白:\n{blank_example}\n提示: 单词释义: {word['meaning']}{phonetic_text}"
        return question

    def check_fill_blank_answer(self, user_answer):
        """检查填空游戏答案"""
        if not self.current_game or self.current_game["type"] != "fill_blank":
            return False, "没有正在进行的游戏"

        word = self.current_game["word"]
        correct = user_answer.lower() == word['word'].lower()

        if correct:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] < 5:
                word['mastery_level'] += 1
            self.streak += 1
            self.score += 8 * self.streak

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return True, f"正确！\n完整例句: {word['example']}\n连续答对: {self.streak}次 | 总分: {self.score}"
        else:
            word['review_count'] += 1
            word['last_reviewed'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if word['mastery_level'] > 0:
                word['mastery_level'] -= 1
            self.streak = 0

            # 自动保存
            if self.recorder:
                self.recorder.auto_save_archive()

            return False, f"错误！正确答案是: {word['word']}\n完整例句: {word['example']}"

    def quick_review(self, num_words=5):
        """快速复习：连续测试多个单词"""
        if not self.words:
            print("没有单词可复习！")
            return

        print(f"\n=== 快速复习模式 === (共{min(num_words, len(self.words))}个单词)")

        if self.game_mode == 'sequential':
            # 顺序模式：从当前索引开始
            words_to_review = []
            for i in range(num_words):
                if self.current_index >= len(self.words):
                    self.current_index = 0
                words_to_review.append(self.words[self.current_index])
                self.current_index += 1
        else:
            # 随机模式
            words_to_review = random.sample(self.words, min(num_words, len(self.words)))

        correct_count = 0

        for i, word in enumerate(words_to_review, 1):
            print(f"\n[{i}/{len(words_to_review)}] 单词: {word['word']}")

            # 显示音标
            pronunciation = word.get('pronunciation', {})
            if pronunciation and pronunciation.get('phonetic'):
                print(f"音标: {pronunciation['phonetic']}")

            print(f"释义: {word['meaning']}")
            if word['example']:
                print(f"例句: {word['example']}")

            input("按Enter键查看下一个单词..." if i < len(words_to_review) else "按Enter键结束复习...")

        print(f"\n快速复习完成！")
        return True


class WordLearningApp:
    def __init__(self, root):
        self.root = root
        self.root.title("英语单词背诵助手 - 发音增强版")
        self.root.geometry("1000x700")

        # 设置最小窗口尺寸
        self.root.minsize(900, 650)

        # 设置窗口图标
        self.set_window_icon()

        # 初始化数据模型
        self.recorder = WordRecorder()
        self.games = None
        self.game_mode = 'random'  # 默认游戏模式为随机

        # 初始化存档列表
        self.archives = []

        # 设置样式
        self.setup_styles()

        # 创建主界面
        self.create_main_frame()

        # 加载存档列表
        self.load_archive_list()

    def set_window_icon(self):
        """设置窗口图标"""
        try:
            # 尝试使用系统默认的文本图标
            icon_data = """R0lGODlhEAAQAIAAAP///wAAACH5BAEAAAAALAAAAAAQABAAAAIOhI+py+0Po5y02otnAQA7"""
            import base64
            import tempfile

            # 创建一个临时的ICO文件
            with tempfile.NamedTemporaryFile(delete=False, suffix='.ico') as tmp:
                tmp.write(base64.b64decode(icon_data))
                tmp_path = tmp.name

            self.root.iconbitmap(tmp_path)
            os.unlink(tmp_path)
        except:
            pass

    def setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()

        # 使用clam主题，它支持更多的样式定制
        style.theme_use('clam')

        # 定义颜色方案（现代浅色主题）
        self.bg_color = "#f8f9fa"
        self.sidebar_color = "#343a40"
        self.card_bg = "#ffffff"
        self.primary_color = "#4a6fa5"
        self.secondary_color = "#6c757d"
        self.success_color = "#28a745"
        self.danger_color = "#dc3545"
        self.warning_color = "#ffc107"
        self.info_color = "#17a2b8"
        self.speak_color = "#6f42c1"  # 新增发音按钮颜色

        # 设置主窗口背景色
        self.root.configure(bg=self.bg_color)

        # 配置标签样式
        style.configure("Title.TLabel",
                        font=("Microsoft YaHei", 24, "bold"),
                        foreground="#2c3e50",
                        background=self.bg_color)

        style.configure("Subtitle.TLabel",
                        font=("Microsoft YaHei", 14),
                        foreground="#495057",
                        background=self.bg_color)

        style.configure("Normal.TLabel",
                        font=("Microsoft YaHei", 11),
                        foreground="#495057",
                        background=self.bg_color)

        style.configure("Card.TLabel",
                        font=("Microsoft YaHei", 10),
                        foreground="#6c757d",
                        background=self.card_bg)

        # 配置按钮样式
        style.configure("Primary.TButton",
                        font=("Microsoft YaHei", 11, "bold"),
                        background=self.primary_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=10)
        style.map("Primary.TButton",
                  background=[('active', '#3a5a85')],
                  relief=[('pressed', 'sunken')])

        style.configure("Secondary.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.secondary_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=8)
        style.map("Secondary.TButton",
                  background=[('active', '#5a6268')])

        style.configure("Success.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.success_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=8)

        style.configure("Danger.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.danger_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=8)

        style.configure("Warning.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.warning_color,
                        foreground="#212529",
                        borderwidth=1,
                        relief="flat",
                        padding=8)

        style.configure("Info.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.info_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=8)

        style.configure("Speak.TButton",
                        font=("Microsoft YaHei", 10),
                        background=self.speak_color,
                        foreground="white",
                        borderwidth=1,
                        relief="flat",
                        padding=8)

        # 配置框架样式
        style.configure("Card.TFrame",
                        background=self.card_bg,
                        relief="solid",
                        borderwidth=1)

        style.configure("Sidebar.TFrame",
                        background=self.sidebar_color)

        # 配置树形视图样式
        style.configure("Treeview",
                        font=("Microsoft YaHei", 10),
                        rowheight=30,
                        background=self.card_bg,
                        fieldbackground=self.card_bg)

        style.configure("Treeview.Heading",
                        font=("Microsoft YaHei", 11, "bold"),
                        background="#e9ecef",
                        foreground="#495057",
                        relief="flat")

        style.map("Treeview.Heading",
                  background=[('active', '#dee2e6')])

        # 配置滚动条样式
        style.configure("Vertical.TScrollbar",
                        background="#e9ecef",
                        troughcolor=self.bg_color,
                        bordercolor=self.bg_color,
                        arrowcolor="#495057")

    def create_main_frame(self):
        """创建主界面"""
        # 创建主容器
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill="both", expand=True)

        # 左侧边栏
        self.create_sidebar(main_container)

        # 右侧主内容区
        self.content_frame = tk.Frame(main_container, bg=self.bg_color)
        self.content_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        # 初始显示欢迎界面
        self.show_welcome_screen()

    def clear_content_frame(self):
        """清空内容区域的所有组件"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def create_sidebar(self, parent):
        """创建左侧边栏"""
        sidebar = tk.Frame(parent, bg=self.sidebar_color, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)  # 固定宽度

        # 侧边栏标题
        title_frame = tk.Frame(sidebar, bg=self.sidebar_color)
        title_frame.pack(fill="x", pady=(20, 30))

        app_name = tk.Label(title_frame, text="单词助手",
                            font=("Microsoft YaHei", 18, "bold"),
                            bg=self.sidebar_color, fg="white")
        app_name.pack()

        app_subtitle = tk.Label(title_frame, text="发音增强版",
                                font=("Microsoft YaHei", 10),
                                bg=self.sidebar_color, fg="#adb5bd")
        app_subtitle.pack()

        # 分隔线
        separator = tk.Frame(sidebar, height=2, bg="#495057")
        separator.pack(fill="x", padx=15, pady=(0, 20))

        # 功能按钮区域
        buttons_frame = tk.Frame(sidebar, bg=self.sidebar_color)
        buttons_frame.pack(fill="x", padx=15)

        # 功能按钮列表
        buttons = [
            ("📂 存档管理", self.show_archive_management),
            ("➕ 添加单词", self.show_add_word),
            ("📚 查看单词", self.show_word_list),
            ("🎮 单词游戏", self.show_game_selection),
            ("📊 学习统计", self.show_statistics),
            ("🔄 导入导出", self.show_import_export),
            ("🔄 合并存档", self.show_merge_archives),
            ("🔊 发音测试", self.show_pronunciation_test),  # 新增发音测试功能
            ("❓ 使用帮助", self.show_help),
            ("💾 手动保存", self.save_current_archive),
        ]

        for text, command in buttons:
            btn = tk.Button(buttons_frame, text=text, command=command,
                            font=("Microsoft YaHei", 11),
                            bg=self.sidebar_color, fg="white",
                            activebackground="#495057",
                            activeforeground="white",
                            anchor="w",
                            relief="flat",
                            padx=15,
                            pady=12)
            btn.pack(fill="x", pady=2)
            # 绑定鼠标悬停事件
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#495057"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.sidebar_color))

        # 分隔线
        separator2 = tk.Frame(sidebar, height=2, bg="#495057")
        separator2.pack(fill="x", padx=15, pady=20)

        # 底部区域
        bottom_frame = tk.Frame(sidebar, bg=self.sidebar_color)
        bottom_frame.pack(side="bottom", fill="x", pady=(0, 20), padx=15)

        # 退出按钮
        exit_btn = tk.Button(bottom_frame, text="🚪 退出程序", command=self.exit_program,
                             font=("Microsoft YaHei", 11),
                             bg="#dc3545", fg="white",
                             activebackground="#c82333",
                             relief="flat",
                             padx=15,
                             pady=10)
        exit_btn.pack(fill="x")

        # 当前存档状态
        self.archive_status_label = tk.Label(bottom_frame, text="未加载存档",
                                             font=("Microsoft YaHei", 9),
                                             bg=self.sidebar_color, fg="#adb5bd")
        self.archive_status_label.pack(pady=(10, 0))

    def update_status(self, message, is_error=False):
        """更新状态信息"""
        if hasattr(self, 'archive_status_label'):
            if self.recorder.current_archive:
                stats = self.recorder.get_word_stats()
                status_text = f"{self.recorder.current_archive} ({stats['total']}单词) - 自动保存已启用"
                color = "#28a745"  # 绿色表示正常
            else:
                status_text = "未加载存档"
                color = "#6c757d"  # 灰色

            self.archive_status_label.config(text=status_text, fg=color)

    def load_archive_list(self):
        """加载存档列表"""
        self.archives = self.recorder.list_archives()

    def show_welcome_screen(self):
        """显示欢迎界面"""
        self.clear_content_frame()

        # 创建欢迎卡片
        welcome_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                relief="solid", borderwidth=1)
        welcome_card.pack(fill="both", expand=True)

        # 欢迎内容
        welcome_content = tk.Frame(welcome_card, bg=self.card_bg)
        welcome_content.pack(expand=True, padx=50, pady=50)

        # 标题
        welcome_title = tk.Label(welcome_content, text="欢迎使用英语单词背诵助手",
                                 font=("Microsoft YaHei", 28, "bold"),
                                 bg=self.card_bg, fg=self.primary_color)
        welcome_title.pack(pady=(0, 20))

        # 描述
        welcome_desc = tk.Label(welcome_content,
                                text="发音增强版 - 自动获取发音，点击即可朗读",
                                font=("Microsoft YaHei", 14),
                                bg=self.card_bg, fg=self.secondary_color)
        welcome_desc.pack(pady=(0, 40))

        # 功能卡片网格
        features_frame = tk.Frame(welcome_content, bg=self.card_bg)
        features_frame.pack(fill="x", pady=(0, 40))

        features = [
            ("🔊 自动发音", "添加单词时自动获取标准发音"),
            ("👂 一键朗读", "点击按钮即可听到单词读音"),
            ("📚 音标显示", "显示单词的标准音标"),
            ("💾 自动保存", "所有操作自动保存，无需手动保存")
        ]

        for i, (title, desc) in enumerate(features):
            if i % 2 == 0:
                row_frame = tk.Frame(features_frame, bg=self.card_bg)
                row_frame.pack(fill="x", pady=10)

            feature_card = tk.Frame(row_frame, bg="#f8f9fa",
                                    relief="solid", borderwidth=1)
            feature_card.pack(side="left", fill="both", expand=True,
                              padx=(0, 10) if i % 2 == 0 else (10, 0))

            tk.Label(feature_card, text=title,
                     font=("Microsoft YaHei", 12, "bold"),
                     bg="#f8f9fa", fg=self.primary_color).pack(pady=(15, 5))

            tk.Label(feature_card, text=desc,
                     font=("Microsoft YaHei", 10),
                     bg="#f8f9fa", fg=self.secondary_color).pack(pady=(0, 15))

        # 快速操作按钮
        quick_actions = tk.Frame(welcome_content, bg=self.card_bg)
        quick_actions.pack()

        if self.archives:
            quick_start_btn = ttk.Button(quick_actions, text="快速开始",
                                         command=self.show_archive_management,
                                         style="Primary.TButton")
            quick_start_btn.pack(side="left", padx=5)
        else:
            new_archive_btn = ttk.Button(quick_actions, text="创建新存档",
                                         command=self.show_archive_management,
                                         style="Primary.TButton")
            new_archive_btn.pack(side="left", padx=5)

    def show_archive_management(self):
        """显示存档管理界面"""
        self.clear_content_frame()

        # 刷新存档列表
        self.load_archive_list()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="存档管理",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        # 当前存档状态卡片
        if self.recorder.current_archive:
            current_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                    relief="solid", borderwidth=1)
            current_card.pack(fill="x", pady=(0, 30))

            tk.Label(current_card, text="当前存档",
                     font=("Microsoft YaHei", 12, "bold"),
                     bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 5))

            archive_info = tk.Frame(current_card, bg=self.card_bg)
            archive_info.pack(fill="x", padx=20, pady=(0, 15))

            tk.Label(archive_info, text=f"名称：{self.recorder.current_archive}",
                     font=("Microsoft YaHei", 11),
                     bg=self.card_bg, fg=self.secondary_color).pack(side="left", padx=(0, 30))

            stats = self.recorder.get_word_stats()
            stats_text = f"单词：{stats['total']} | 掌握：{stats['mastered']} | 学习：{stats['learning']}"
            tk.Label(archive_info, text=stats_text,
                     font=("Microsoft YaHei", 11),
                     bg=self.card_bg, fg=self.secondary_color).pack(side="left")

        # 创建新存档卡片
        create_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        create_card.pack(fill="x", pady=(0, 30))

        tk.Label(create_card, text="创建新存档",
                 font=("Microsoft YaHei", 12, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        create_form = tk.Frame(create_card, bg=self.card_bg)
        create_form.pack(fill="x", padx=20, pady=(0, 15))

        tk.Label(create_form, text="存档名称：",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(side="left", padx=(0, 10))

        self.new_archive_entry = tk.Entry(create_form, font=("Microsoft YaHei", 11),
                                          width=30, relief="solid", borderwidth=1)
        self.new_archive_entry.pack(side="left", padx=(0, 15))
        self.new_archive_entry.focus_set()

        create_btn = ttk.Button(create_form, text="创建",
                                command=self.create_new_archive,
                                style="Primary.TButton")
        create_btn.pack(side="left")

        # 存档列表卡片
        list_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        list_card.pack(fill="both", expand=True)

        tk.Label(list_card, text="已有存档",
                 font=("Microsoft YaHei", 12, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        if self.archives:
            # 创建列表框架
            list_container = tk.Frame(list_card, bg=self.card_bg)
            list_container.pack(fill="both", expand=True, padx=20, pady=(0, 15))

            # 创建滚动区域
            canvas = tk.Canvas(list_container, bg=self.card_bg, highlightthickness=0)
            scrollbar = ttk.Scrollbar(list_container, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=self.card_bg)

            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )

            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)

            # 添加存档项
            for archive in self.archives:
                archive_item = tk.Frame(scrollable_frame, bg=self.card_bg)
                archive_item.pack(fill="x", pady=5)

                tk.Label(archive_item, text=archive,
                         font=("Microsoft YaHei", 11),
                         bg=self.card_bg, width=30, anchor="w").pack(side="left")

                load_btn = ttk.Button(archive_item, text="加载",
                                      command=lambda a=archive: self.load_existing_archive(a),
                                      style="Success.TButton")
                load_btn.pack(side="right", padx=(5, 0))

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            empty_label = tk.Label(list_card, text="暂无存档，请先创建一个新存档",
                                   font=("Microsoft YaHei", 11),
                                   bg=self.card_bg, fg=self.secondary_color)
            empty_label.pack(pady=50)

    def create_new_archive(self):
        """创建新存档"""
        archive_name = self.new_archive_entry.get().strip()
        if not archive_name:
            messagebox.showwarning("提示", "请输入存档名称！")
            self.new_archive_entry.focus_set()
            return

        success, message = self.recorder.create_archive(archive_name)
        if success:
            messagebox.showinfo("成功", message)
            self.new_archive_entry.delete(0, tk.END)
            self.update_status(message)
            self.show_archive_management()  # 刷新界面
        else:
            messagebox.showerror("错误", message)
            self.new_archive_entry.focus_set()

    def load_existing_archive(self, archive_name):
        """加载已有存档"""
        success, message = self.recorder.load_archive(archive_name)
        if success:
            self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)
            # 显示明确的加载成功提示
            messagebox.showinfo("加载成功", message)
            self.update_status(message)
            self.show_archive_management()  # 刷新界面
        else:
            messagebox.showerror("错误", message)

    def show_add_word(self):
        """显示添加单词界面"""
        if not self.recorder.current_archive:
            messagebox.showwarning("提示", "请先创建或加载一个存档！")
            return

        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="添加新单词",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        current_label = tk.Label(title_frame,
                                 text=f"当前存档：{self.recorder.current_archive} (自动保存并获取发音)",
                                 font=("Microsoft YaHei", 12),
                                 bg=self.bg_color, fg=self.success_color)
        current_label.pack(anchor="w", pady=(5, 0))

        # 表单卡片
        form_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        form_card.pack(fill="both", expand=True)

        # 表单内容
        form_content = tk.Frame(form_card, bg=self.card_bg)
        form_content.pack(padx=30, pady=30, fill="both", expand=True)

        # 单词输入
        word_frame = tk.Frame(form_content, bg=self.card_bg)
        word_frame.pack(fill="x", pady=(0, 20))

        tk.Label(word_frame, text="单词 *",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        self.word_entry = tk.Entry(word_frame, font=("Microsoft YaHei", 12),
                                   relief="solid", borderwidth=1)
        self.word_entry.pack(fill="x", pady=(5, 0))
        self.word_entry.focus_set()

        # 释义输入
        meaning_frame = tk.Frame(form_content, bg=self.card_bg)
        meaning_frame.pack(fill="x", pady=(0, 20))

        tk.Label(meaning_frame, text="释义 *",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        self.meaning_entry = tk.Entry(meaning_frame, font=("Microsoft YaHei", 12),
                                      relief="solid", borderwidth=1)
        self.meaning_entry.pack(fill="x", pady=(5, 0))

        # 例句输入
        example_frame = tk.Frame(form_content, bg=self.card_bg)
        example_frame.pack(fill="x", pady=(0, 20))

        tk.Label(example_frame, text="例句",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        self.example_entry = tk.Text(example_frame, font=("Microsoft YaHei", 11),
                                     height=3, relief="solid", borderwidth=1)
        self.example_entry.pack(fill="x", pady=(5, 0))

        # 注释输入
        notes_frame = tk.Frame(form_content, bg=self.card_bg)
        notes_frame.pack(fill="x", pady=(0, 20))

        tk.Label(notes_frame, text="注释",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        self.notes_entry = tk.Text(notes_frame, font=("Microsoft YaHei", 11),
                                   height=3, relief="solid", borderwidth=1)
        self.notes_entry.pack(fill="x", pady=(5, 0))

        # 操作按钮
        button_frame = tk.Frame(form_content, bg=self.card_bg)
        button_frame.pack(fill="x", pady=(20, 0))

        add_btn = ttk.Button(button_frame, text="添加单词",
                             command=self.add_new_word,
                             style="Primary.TButton")
        add_btn.pack(side="left", padx=(0, 10))

        clear_btn = ttk.Button(button_frame, text="清空表单",
                               command=self.clear_add_form,
                               style="Secondary.TButton")
        clear_btn.pack(side="left")

        # 测试发音按钮
        test_speak_btn = ttk.Button(button_frame, text="测试发音",
                                    command=self.test_speak_current_word,
                                    style="Speak.TButton")
        test_speak_btn.pack(side="left", padx=(10, 0))

        # 绑定回车键
        self.word_entry.bind('<Return>', lambda e: self.meaning_entry.focus_set())
        self.meaning_entry.bind('<Return>', lambda e: self.example_entry.focus_set())

        # 在例句输入框中按Tab键跳转到注释输入框
        self.example_entry.bind('<Tab>', lambda e: self.notes_entry.focus_set())

        # 在注释输入框中按Control+Enter提交
        self.notes_entry.bind('<Control-Return>', lambda e: self.add_new_word())

        # 更好的方案：在例句和注释输入框中都支持回车键提交
        self.example_entry.bind('<Return>', self.handle_example_return)
        self.notes_entry.bind('<Return>', self.handle_notes_return)

        # 提示文本
        tip_label = tk.Label(form_content,
                             text="提示：添加单词时会自动获取发音，使用Tab键在输入框之间切换",
                             font=("Microsoft YaHei", 9),
                             bg=self.card_bg, fg=self.secondary_color)
        tip_label.pack(pady=(20, 0))

    def test_speak_current_word(self):
        """测试当前输入单词的发音"""
        word = self.word_entry.get().strip()
        if not word:
            messagebox.showwarning("提示", "请输入要测试的单词！")
            self.word_entry.focus_set()
            return

        # 在新线程中执行发音测试，避免阻塞界面
        def speak_thread():
            success, message = self.recorder.speak_word(word)
            if not success:
                self.root.after(0, lambda: messagebox.showerror("错误", message))
            else:
                self.root.after(0, lambda: self.update_status(f"正在朗读: {word}"))

        threading.Thread(target=speak_thread, daemon=True).start()

    def handle_example_return(self, event):
        """处理例句输入框的回车键"""
        # 获取当前光标位置
        cursor_pos = self.example_entry.index(tk.INSERT)
        line, col = map(int, cursor_pos.split('.'))

        # 获取当前行文本
        line_text = self.example_entry.get(f"{line}.0", f"{line}.end")

        if col == len(line_text):  # 光标在行末
            # 插入换行符
            self.example_entry.insert(tk.INSERT, "\n")
        else:
            # 跳转到注释输入框
            self.notes_entry.focus_set()
            return "break"  # 阻止默认行为

    def handle_notes_return(self, event):
        """处理注释输入框的回车键"""
        # 获取当前光标位置
        cursor_pos = self.notes_entry.index(tk.INSERT)
        line, col = map(int, cursor_pos.split('.'))

        # 获取当前行文本
        line_text = self.notes_entry.get(f"{line}.0", f"{line}.end")

        if col == len(line_text):  # 光标在行末
            # 插入换行符
            self.notes_entry.insert(tk.INSERT, "\n")
        else:
            # 提交表单
            self.add_new_word()
            return "break"  # 阻止默认行为

    def add_new_word(self):
        """添加新单词"""
        word = self.word_entry.get().strip()
        meaning = self.meaning_entry.get().strip()
        example = self.example_entry.get("1.0", tk.END).strip()
        notes = self.notes_entry.get("1.0", tk.END).strip()

        if not word:
            messagebox.showwarning("提示", "请输入单词！")
            self.word_entry.focus_set()
            return

        if not meaning:
            messagebox.showwarning("提示", "请输入单词释义！")
            self.meaning_entry.focus_set()
            return

        success, message = self.recorder.add_word(word, meaning, example, notes)
        if success:
            messagebox.showinfo("成功", message)
            self.clear_add_form()
            self.update_status(message)
        else:
            messagebox.showerror("错误", message)
            self.word_entry.focus_set()

    def clear_add_form(self):
        """清空添加单词表单"""
        self.word_entry.delete(0, tk.END)
        self.meaning_entry.delete(0, tk.END)
        self.example_entry.delete("1.0", tk.END)
        self.notes_entry.delete("1.0", tk.END)
        self.word_entry.focus_set()

    def show_word_list(self):
        """显示单词列表界面"""
        if not self.recorder.current_archive or not self.recorder.words:
            messagebox.showwarning("提示", "当前存档中没有单词！")
            return

        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="单词列表",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        stats = self.recorder.get_word_stats()
        stats_label = tk.Label(title_frame,
                               text=f"共 {stats['total']} 个单词 | 已掌握：{stats['mastered']} | 学习中：{stats['learning']}",
                               font=("Microsoft YaHei", 12),
                               bg=self.bg_color, fg=self.secondary_color)
        stats_label.pack(anchor="w", pady=(5, 0))

        # 搜索栏
        search_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        search_card.pack(fill="x", pady=(0, 20))

        search_frame = tk.Frame(search_card, bg=self.card_bg)
        search_frame.pack(padx=20, pady=15)

        tk.Label(search_frame, text="搜索：",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(side="left", padx=(0, 10))

        self.search_entry = tk.Entry(search_frame, font=("Microsoft YaHei", 11),
                                     width=30, relief="solid", borderwidth=1)
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind('<Return>', lambda e: self.search_words())

        search_btn = ttk.Button(search_frame, text="搜索",
                                command=self.search_words,
                                style="Primary.TButton")
        search_btn.pack(side="left", padx=(0, 10))

        show_all_btn = ttk.Button(search_frame, text="显示全部",
                                  command=self.show_word_list,
                                  style="Secondary.TButton")
        show_all_btn.pack(side="left")

        # 单词列表卡片
        list_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        list_card.pack(fill="both", expand=True)

        # 创建树形视图框架
        tree_frame = tk.Frame(list_card, bg=self.card_bg)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 创建树形视图
        columns = ("word", "phonetic", "meaning", "mastery", "review", "date")
        self.word_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)

        # 设置列标题
        self.word_tree.heading("word", text="单词")
        self.word_tree.heading("phonetic", text="音标")
        self.word_tree.heading("meaning", text="释义")
        self.word_tree.heading("mastery", text="掌握程度")
        self.word_tree.heading("review", text="复习次数")
        self.word_tree.heading("date", text="添加日期")

        # 设置列宽度
        self.word_tree.column("word", width=120, anchor="w")
        self.word_tree.column("phonetic", width=100, anchor="w")
        self.word_tree.column("meaning", width=200, anchor="w")
        self.word_tree.column("mastery", width=80, anchor="center")
        self.word_tree.column("review", width=70, anchor="center")
        self.word_tree.column("date", width=90, anchor="center")

        # 添加滚动条
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.word_tree.yview)
        self.word_tree.configure(yscrollcommand=scrollbar.set)

        self.word_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 操作按钮
        button_frame = tk.Frame(list_card, bg=self.card_bg)
        button_frame.pack(fill="x", padx=20, pady=(0, 15))

        # 第一行按钮
        button_row1 = tk.Frame(button_frame, bg=self.card_bg)
        button_row1.pack(fill="x", pady=(0, 10))

        edit_btn = ttk.Button(button_row1, text="编辑选中单词",
                              command=self.edit_selected_word,
                              style="Primary.TButton")
        edit_btn.pack(side="left", padx=(0, 10))

        delete_btn = ttk.Button(button_row1, text="删除选中单词",
                                command=self.delete_selected_word,
                                style="Danger.TButton")
        delete_btn.pack(side="left", padx=(0, 10))

        # 第二行按钮（发音相关）
        button_row2 = tk.Frame(button_frame, bg=self.card_bg)
        button_row2.pack(fill="x")

        speak_btn = ttk.Button(button_row2, text="朗读选中单词",
                               command=self.speak_selected_word,
                               style="Speak.TButton")
        speak_btn.pack(side="left", padx=(0, 10))

        update_pronunciation_btn = ttk.Button(button_row2, text="更新发音信息",
                                              command=self.update_selected_pronunciation,
                                              style="Info.TButton")
        update_pronunciation_btn.pack(side="left")

        # 填充数据
        self.populate_word_tree()

        # 绑定双击事件编辑单词
        self.word_tree.bind('<Double-Button-1>', lambda e: self.edit_selected_word())

    def populate_word_tree(self, words=None):
        """填充单词树形视图"""
        # 清空现有数据
        for item in self.word_tree.get_children():
            self.word_tree.delete(item)

        # 使用提供的单词列表或所有单词
        if words is None:
            words = self.recorder.words

        # 添加数据
        for word in words:
            # 获取音标
            phonetic = ""
            pronunciation = word.get('pronunciation', {})
            if pronunciation:
                if pronunciation.get('phonetic'):
                    phonetic = pronunciation['phonetic']
                elif pronunciation.get('phonetics'):
                    for ph in pronunciation['phonetics']:
                        if ph.get('text'):
                            phonetic = ph['text']
                            break

            # 获取掌握程度星号表示
            mastery_level = word['mastery_level']
            mastery_stars = "★" * mastery_level + "☆" * (5 - mastery_level)

            self.word_tree.insert("", "end", values=(
                word['word'],
                phonetic,
                word['meaning'][:25] + "..." if len(word['meaning']) > 25 else word['meaning'],
                mastery_stars,
                word['review_count'],
                word['added_date']
            ))

    def search_words(self):
        """搜索单词"""
        if not self.recorder.words:
            return

        keyword = self.search_entry.get().strip().lower()
        if not keyword:
            self.populate_word_tree()
            return

        # 搜索匹配的单词
        matched_words = []
        for word in self.recorder.words:
            if (keyword in word['word'].lower() or
                    keyword in word['meaning'].lower() or
                    keyword in word.get('example', '').lower() or
                    keyword in word.get('notes', '').lower()):
                matched_words.append(word)

        if matched_words:
            self.populate_word_tree(matched_words)
            self.update_status(f"找到 {len(matched_words)} 个匹配的单词")
        else:
            self.populate_word_tree([])
            messagebox.showinfo("搜索结果", f"没有找到包含 '{keyword}' 的单词")

    def speak_selected_word(self):
        """朗读选中的单词"""
        selection = self.word_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个单词！")
            return

        # 获取选中的单词
        item = self.word_tree.item(selection[0])
        word = item['values'][0]

        # 在新线程中执行发音，避免阻塞界面
        def speak_thread():
            # 首先尝试播放在线音频发音
            success, message = self.recorder.play_audio_pronunciation(word)

            # 如果在线音频失败，使用TTS朗读
            if not success:
                success, message = self.recorder.speak_word(word)

            # 更新状态
            if success:
                self.root.after(0, lambda: self.update_status(message))
            else:
                self.root.after(0, lambda: messagebox.showwarning("提示", message))

        threading.Thread(target=speak_thread, daemon=True).start()

    def update_selected_pronunciation(self):
        """更新选中单词的发音信息"""
        selection = self.word_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个单词！")
            return

        # 获取选中的单词
        item = self.word_tree.item(selection[0])
        word = item['values'][0]

        # 在新线程中更新发音信息
        def update_thread():
            success, message = self.recorder.update_word_pronunciation(word)
            self.root.after(0, lambda: self.handle_pronunciation_update_result(success, message, word))

        threading.Thread(target=update_thread, daemon=True).start()

    def handle_pronunciation_update_result(self, success, message, word):
        """处理发音更新结果"""
        if success:
            messagebox.showinfo("成功", message)
            self.update_status(message)
            self.show_word_list()  # 刷新列表
        else:
            messagebox.showerror("错误", message)

    def delete_selected_word(self):
        """删除选中的单词"""
        selection = self.word_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个单词！")
            return

        # 获取选中的单词
        item = self.word_tree.item(selection[0])
        word = item['values'][0]

        # 确认删除
        if messagebox.askyesno("确认删除", f"确定要删除单词 '{word}' 吗？"):
            success, message = self.recorder.delete_word(word)
            if success:
                messagebox.showinfo("成功", message)
                self.update_status(message)
                self.show_word_list()  # 刷新列表
            else:
                messagebox.showerror("错误", message)

    def edit_selected_word(self):
        """编辑选中的单词"""
        selection = self.word_tree.selection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个单词！")
            return

        # 获取选中的单词
        item = self.word_tree.item(selection[0])
        word_text = item['values'][0]

        # 查找单词完整信息
        word_index = self.recorder.find_word_index(word_text)
        if word_index < 0:
            messagebox.showerror("错误", f"未找到单词: {word_text}")
            return

        word_info = self.recorder.words[word_index]

        # 打开编辑窗口
        self.show_edit_word_window(word_info)

    def show_edit_word_window(self, word_info):
        """显示单词编辑窗口"""
        edit_window = tk.Toplevel(self.root)
        edit_window.title(f"编辑单词: {word_info['word']}")
        edit_window.geometry("600x700")  # 增加窗口高度
        edit_window.configure(bg=self.bg_color)
        edit_window.transient(self.root)  # 设置为子窗口

        # 标题
        title_label = tk.Label(edit_window, text=f"编辑单词: {word_info['word']}",
                               font=("Microsoft YaHei", 18, "bold"),
                               bg=self.bg_color, fg=self.primary_color)
        title_label.pack(pady=(20, 15))

        # 发音信息显示
        pronunciation_frame = tk.Frame(edit_window, bg=self.card_bg,
                                       relief="solid", borderwidth=1)
        pronunciation_frame.pack(fill="x", padx=20, pady=(0, 15))

        pronunciation_content = tk.Frame(pronunciation_frame, bg=self.card_bg)
        pronunciation_content.pack(padx=15, pady=10)

        # 显示音标
        phonetic_text = "暂无音标"
        pronunciation = word_info.get('pronunciation', {})
        if pronunciation:
            if pronunciation.get('phonetic'):
                phonetic_text = pronunciation['phonetic']
            elif pronunciation.get('phonetics'):
                for phonetic in pronunciation['phonetics']:
                    if phonetic.get('text'):
                        phonetic_text = phonetic['text']
                        break

        tk.Label(pronunciation_content, text=f"音标: {phonetic_text}",
                 font=("Microsoft YaHei", 12),
                 bg=self.card_bg, fg=self.secondary_color).pack(anchor="w")

        # 发音状态
        status_text = word_info.get('pronunciation_status', '未获取发音')
        status_color = self.success_color if "已" in status_text else self.secondary_color
        tk.Label(pronunciation_content, text=f"状态: {status_text}",
                 font=("Microsoft YaHei", 10),
                 bg=self.card_bg, fg=status_color).pack(anchor="w", pady=(5, 0))

        # 发音按钮
        pronunciation_buttons = tk.Frame(pronunciation_content, bg=self.card_bg)
        pronunciation_buttons.pack(fill="x", pady=(10, 0))

        # 测试发音按钮
        test_speak_btn = ttk.Button(pronunciation_buttons, text="测试发音",
                                    command=lambda: self.test_speak_in_window(word_info['word'], edit_window),
                                    style="Speak.TButton")
        test_speak_btn.pack(side="left", padx=(0, 10))

        # 更新发音按钮
        update_pronunciation_btn = ttk.Button(pronunciation_buttons, text="更新发音",
                                              command=lambda: self.update_pronunciation_in_window(word_info['word'],
                                                                                                  edit_window),
                                              style="Info.TButton")
        update_pronunciation_btn.pack(side="left")

        # 表单卡片
        form_card = tk.Frame(edit_window, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        form_card.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # 使用Canvas和Scrollbar来支持滚动
        canvas = tk.Canvas(form_card, bg=self.card_bg, highlightthickness=0)
        scrollbar = ttk.Scrollbar(form_card, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.card_bg)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # 表单内容
        form_content = tk.Frame(scrollable_frame, bg=self.card_bg)
        form_content.pack(padx=20, pady=20, fill="both", expand=True)

        # 单词输入
        word_frame = tk.Frame(form_content, bg=self.card_bg)
        word_frame.pack(fill="x", pady=(0, 15))

        tk.Label(word_frame, text="单词 *",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        edit_word_entry = tk.Entry(word_frame, font=("Microsoft YaHei", 12),
                                   relief="solid", borderwidth=1)
        edit_word_entry.insert(0, word_info['word'])
        edit_word_entry.pack(fill="x", pady=(5, 0))

        # 释义输入
        meaning_frame = tk.Frame(form_content, bg=self.card_bg)
        meaning_frame.pack(fill="x", pady=(0, 15))

        tk.Label(meaning_frame, text="释义 *",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        edit_meaning_entry = tk.Entry(meaning_frame, font=("Microsoft YaHei", 12),
                                      relief="solid", borderwidth=1)
        edit_meaning_entry.insert(0, word_info['meaning'])
        edit_meaning_entry.pack(fill="x", pady=(5, 0))

        # 例句输入
        example_frame = tk.Frame(form_content, bg=self.card_bg)
        example_frame.pack(fill="x", pady=(0, 15))

        tk.Label(example_frame, text="例句",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        edit_example_text = tk.Text(example_frame, font=("Microsoft YaHei", 11),
                                    height=3, relief="solid", borderwidth=1)
        edit_example_text.pack(fill="x", pady=(5, 0))
        edit_example_text.insert("1.0", word_info.get('example', ''))

        # 注释输入
        notes_frame = tk.Frame(form_content, bg=self.card_bg)
        notes_frame.pack(fill="x", pady=(0, 20))

        tk.Label(notes_frame, text="注释",
                 font=("Microsoft YaHei", 11, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w")

        edit_notes_text = tk.Text(notes_frame, font=("Microsoft YaHei", 11),
                                  height=3, relief="solid", borderwidth=1)
        edit_notes_text.pack(fill="x", pady=(5, 0))
        edit_notes_text.insert("1.0", word_info.get('notes', ''))

        # 统计信息
        info_frame = tk.Frame(form_content, bg="#f8f9fa",
                              relief="solid", borderwidth=1)
        info_frame.pack(fill="x", pady=(0, 20))

        info_text = f"添加日期: {word_info['added_date']} | 复习次数: {word_info['review_count']} | 掌握程度: {word_info['mastery_level']}/5"
        info_label = tk.Label(info_frame, text=info_text,
                              font=("Microsoft YaHei", 10),
                              bg="#f8f9fa", fg=self.secondary_color)
        info_label.pack(padx=15, pady=10)

        # 按钮区域
        button_frame = tk.Frame(form_content, bg=self.card_bg)
        button_frame.pack(fill="x", pady=(20, 0))

        def save_edits():
            """保存编辑"""
            new_word = edit_word_entry.get().strip()
            new_meaning = edit_meaning_entry.get().strip()
            new_example = edit_example_text.get("1.0", tk.END).strip()
            new_notes = edit_notes_text.get("1.0", tk.END).strip()

            if not new_word:
                messagebox.showwarning("提示", "单词不能为空！")
                return

            if not new_meaning:
                messagebox.showwarning("提示", "释义不能为空！")
                return

            success, message = self.recorder.update_word(
                word_info['word'], new_word, new_meaning, new_example, new_notes
            )

            if success:
                messagebox.showinfo("成功", message)
                self.update_status(message)
                edit_window.destroy()
                self.show_word_list()  # 刷新单词列表
            else:
                messagebox.showerror("错误", message)

        # 保存按钮
        save_btn = ttk.Button(button_frame, text="保存修改",
                              command=save_edits,
                              style="Primary.TButton")
        save_btn.pack(side="left", padx=(0, 10), pady=5)

        # 取消按钮
        cancel_btn = ttk.Button(button_frame, text="取消",
                                command=edit_window.destroy,
                                style="Secondary.TButton")
        cancel_btn.pack(side="left", pady=5)

        # 绑定回车键
        edit_word_entry.bind('<Return>', lambda e: edit_meaning_entry.focus_set())
        edit_meaning_entry.bind('<Return>', lambda e: edit_example_text.focus_set())
        edit_example_text.bind('<Tab>', lambda e: edit_notes_text.focus_set())
        edit_notes_text.bind('<Return>', lambda e: save_edits())

        # 将canvas和滚动条打包
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 确保窗口显示在屏幕中央
        edit_window.update_idletasks()
        width = edit_window.winfo_width()
        height = edit_window.winfo_height()
        x = (edit_window.winfo_screenwidth() // 2) - (width // 2)
        y = (edit_window.winfo_screenheight() // 2) - (height // 2)
        edit_window.geometry(f'{width}x{height}+{x}+{y}')

    def test_speak_in_window(self, word, window):
        """在编辑窗口中测试发音"""

        # 在新线程中执行发音，避免阻塞界面
        def speak_thread():
            success, message = self.recorder.speak_word(word)
            if not success:
                window.after(0, lambda: messagebox.showerror("错误", message))
            else:
                window.after(0, lambda: self.update_status(f"正在朗读: {word}"))

        threading.Thread(target=speak_thread, daemon=True).start()

    def update_pronunciation_in_window(self, word, window):
        """在编辑窗口中更新发音"""

        # 在新线程中更新发音信息
        def update_thread():
            success, message = self.recorder.update_word_pronunciation(word)
            if success:
                window.after(0, lambda: messagebox.showinfo("成功", message))
                window.after(0, window.destroy)  # 关闭编辑窗口
                window.after(0, self.show_word_list)  # 刷新列表
            else:
                window.after(0, lambda: messagebox.showerror("错误", message))

        threading.Thread(target=update_thread, daemon=True).start()

    def show_game_selection(self):
        """显示游戏选择界面"""
        if not self.recorder.current_archive or not self.recorder.words:
            messagebox.showwarning("提示", "当前存档中没有单词！请先添加单词。")
            return

        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="单词游戏",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        desc_label = tk.Label(title_frame,
                              text="选择游戏模式，通过趣味方式巩固单词记忆",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        desc_label.pack(anchor="w", pady=(5, 0))

        # 游戏模式选择
        mode_frame = tk.Frame(self.content_frame, bg=self.card_bg,
                              relief="solid", borderwidth=1)
        mode_frame.pack(fill="x", pady=(0, 20))

        mode_content = tk.Frame(mode_frame, bg=self.card_bg)
        mode_content.pack(padx=20, pady=15)

        tk.Label(mode_content, text="游戏模式：",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(side="left", padx=(0, 15))

        # 创建模式选择变量
        self.game_mode_var = tk.StringVar(value=self.game_mode)

        random_mode_btn = tk.Radiobutton(mode_content, text="随机模式",
                                         variable=self.game_mode_var, value="random",
                                         font=("Microsoft YaHei", 10),
                                         bg=self.card_bg,
                                         command=self.update_game_mode)
        random_mode_btn.pack(side="left", padx=(0, 20))

        sequential_mode_btn = tk.Radiobutton(mode_content, text="顺序模式",
                                             variable=self.game_mode_var, value="sequential",
                                             font=("Microsoft YaHei", 10),
                                             bg=self.card_bg,
                                             command=self.update_game_mode)
        sequential_mode_btn.pack(side="left")

        # 游戏卡片容器
        games_container = tk.Frame(self.content_frame, bg=self.bg_color)
        games_container.pack(fill="both", expand=True)

        # 游戏卡片列表
        games = [
            ("🧠 拼写游戏", "根据释义拼写单词\n\n锻炼单词拼写能力，适合基础练习",
             self.start_spelling_game, "#4a6fa5"),
            ("🎯 释义选择", "根据单词选择正确释义\n\n快速识别单词含义，加强记忆",
             self.start_meaning_game, "#28a745"),
            ("📝 填空游戏", "在例句中填空\n\n结合语境理解单词用法",
             self.start_fill_blank_game, "#ffc107"),
            ("📖 快速复习", "浏览复习多个单词\n\n快速回顾已学单词",
             self.start_quick_review, "#17a2b8"),
        ]

        # 创建2x2网格布局
        for i, (title, desc, command, color) in enumerate(games):
            row = i // 2
            col = i % 2

            game_card = tk.Frame(games_container, bg=self.card_bg,
                                 relief="solid", borderwidth=1)
            game_card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            games_container.grid_rowconfigure(row, weight=1)
            games_container.grid_columnconfigure(col, weight=1)

            # 游戏卡片内容
            card_content = tk.Frame(game_card, bg=self.card_bg)
            card_content.pack(expand=True, padx=20, pady=20)

            # 游戏图标和标题
            title_label = tk.Label(card_content, text=title,
                                   font=("Microsoft YaHei", 16, "bold"),
                                   bg=self.card_bg, fg=color)
            title_label.pack(anchor="w", pady=(0, 15))

            # 游戏描述
            desc_label = tk.Label(card_content, text=desc,
                                  font=("Microsoft YaHei", 11),
                                  bg=self.card_bg, fg=self.secondary_color,
                                  justify="left")
            desc_label.pack(anchor="w", pady=(0, 25))

            # 开始按钮
            start_btn = tk.Button(card_content, text="开始游戏",
                                  command=command,
                                  font=("Microsoft YaHei", 11, "bold"),
                                  bg=color, fg="white",
                                  activebackground=color,
                                  relief="flat",
                                  padx=20, pady=8)
            start_btn.pack(side="bottom", anchor="e")

            # 悬停效果
            start_btn.bind("<Enter>", lambda e, b=start_btn, c=color:
            b.config(bg=self.darken_color(c)))
            start_btn.bind("<Leave>", lambda e, b=start_btn, c=color:
            b.config(bg=c))

    def update_game_mode(self):
        """更新游戏模式"""
        self.game_mode = self.game_mode_var.get()
        if self.games:
            self.games.game_mode = self.game_mode
            self.games.current_index = 0  # 重置顺序模式的索引

    def darken_color(self, color):
        """使颜色变暗"""
        # 简化处理，实际应该解析RGB值
        if color == "#4a6fa5":
            return "#3a5a85"
        elif color == "#28a745":
            return "#218838"
        elif color == "#ffc107":
            return "#e0a800"
        elif color == "#17a2b8":
            return "#138496"
        return color

    def start_spelling_game(self):
        """开始拼写游戏"""
        # 每次开始游戏时创建新的游戏实例
        self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)

        self.clear_content_frame()

        # 显示当前模式
        mode_text = "随机模式" if self.game_mode == 'random' else "顺序模式"

        # 游戏标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="拼写游戏",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#4a6fa5")
        title_label.pack(anchor="w")

        mode_label = tk.Label(title_frame, text=f"模式：{mode_text}",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        mode_label.pack(anchor="w", pady=(5, 0))

        # 游戏状态
        stats_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        stats_frame.pack(fill="x", pady=(0, 20))

        self.streak_label = tk.Label(stats_frame, text="连续答对: 0次",
                                     font=("Microsoft YaHei", 12),
                                     bg=self.bg_color, fg=self.secondary_color)
        self.streak_label.pack(side="left", padx=20)

        self.score_label = tk.Label(stats_frame, text="总分: 0",
                                    font=("Microsoft YaHei", 12),
                                    bg=self.bg_color, fg=self.secondary_color)
        self.score_label.pack(side="left", padx=20)

        # 游戏区域
        game_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        game_card.pack(fill="both", expand=True)

        # 问题区域
        question_frame = tk.Frame(game_card, bg=self.card_bg)
        question_frame.pack(fill="both", expand=True, padx=30, pady=30)

        self.question_label = tk.Label(question_frame, text="点击开始按钮开始游戏",
                                       font=("Microsoft YaHei", 14),
                                       bg=self.card_bg, fg=self.secondary_color,
                                       wraplength=500)
        self.question_label.pack(expand=True)

        # 答案区域
        answer_frame = tk.Frame(game_card, bg=self.card_bg)
        answer_frame.pack(fill="x", padx=30, pady=(0, 30))

        tk.Label(answer_frame, text="你的答案：",
                 font=("Microsoft YaHei", 12),
                 bg=self.card_bg).pack(side="left", padx=(0, 10))

        self.answer_entry = tk.Entry(answer_frame, font=("Microsoft YaHei", 12),
                                     width=30, relief="solid", borderwidth=1)
        self.answer_entry.pack(side="left", padx=(0, 15))
        self.answer_entry.config(state="disabled")

        self.submit_btn = ttk.Button(answer_frame, text="开始游戏",
                                     command=self.next_spelling_question,
                                     style="Primary.TButton")
        self.submit_btn.pack(side="left", padx=(0, 10))

        # 发音按钮
        self.speak_btn = ttk.Button(answer_frame, text="🔊 听发音",
                                    command=self.speak_current_game_word,
                                    style="Speak.TButton")
        self.speak_btn.pack(side="left")
        self.speak_btn.config(state="disabled")  # 初始禁用

        # 结果区域
        self.result_label = tk.Label(self.content_frame, text="",
                                     font=("Microsoft YaHei", 12),
                                     bg=self.bg_color, fg=self.secondary_color)
        self.result_label.pack(pady=(20, 0))

        # 控制按钮
        control_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        control_frame.pack(fill="x", pady=(20, 0))

        back_btn = ttk.Button(control_frame, text="返回游戏选择",
                              command=self.show_game_selection,
                              style="Secondary.TButton")
        back_btn.pack()

    def speak_current_game_word(self):
        """朗读当前游戏单词"""
        if hasattr(self.games, 'current_game') and self.games.current_game:
            word = self.games.current_game.get('word', {})
            if isinstance(word, dict) and 'word' in word:
                word_text = word['word']

                # 在新线程中执行发音，避免阻塞界面
                def speak_thread():
                    success, message = self.recorder.speak_word(word_text)
                    if success:
                        self.root.after(0, lambda: self.update_status(f"正在朗读: {word_text}"))
                    else:
                        self.root.after(0, lambda: messagebox.showwarning("提示", message))

                threading.Thread(target=speak_thread, daemon=True).start()
        else:
            messagebox.showwarning("提示", "没有正在进行的游戏！")

    def next_spelling_question(self):
        """获取下一道拼写题"""
        # 更新按钮文本
        self.submit_btn.config(text="提交答案",
                               command=self.check_spelling_answer)

        # 启用答案输入框和发音按钮
        self.answer_entry.config(state="normal")
        self.speak_btn.config(state="normal")
        self.answer_entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.answer_entry.focus_set()

        # 绑定回车键
        self.answer_entry.bind('<Return>', lambda e: self.check_spelling_answer())

        # 获取问题
        question = self.games.spelling_game_question()
        if question:
            self.question_label.config(text=question, fg="#2c3e50")
        else:
            messagebox.showinfo("提示", "没有足够的单词进行游戏！")
            self.show_game_selection()

    def check_spelling_answer(self):
        """检查拼写游戏答案"""
        user_answer = self.answer_entry.get().strip()
        if not user_answer:
            messagebox.showwarning("提示", "请输入答案！")
            self.answer_entry.focus_set()
            return

        correct, message = self.games.check_spelling_answer(user_answer)

        # 更新状态
        self.streak_label.config(text=f"连续答对: {self.games.streak}次")
        self.score_label.config(text=f"总分: {self.games.score}")

        # 显示结果
        color = self.success_color if correct else self.danger_color
        self.result_label.config(text=message, fg=color)

        # 禁用答案输入框和发音按钮
        self.answer_entry.config(state="disabled")
        self.speak_btn.config(state="disabled")

        # 如果答对了，1.5秒后自动跳转到下一题
        if correct:
            self.result_label.after(1500, self.next_spelling_question)
        else:
            # 答错了，需要手动继续
            self.submit_btn.config(text="下一题",
                                   command=self.next_spelling_question)

    def start_meaning_game(self):
        """开始释义选择游戏"""
        # 每次开始游戏时创建新的游戏实例
        self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)

        self.clear_content_frame()

        # 显示当前模式
        mode_text = "随机模式" if self.game_mode == 'random' else "顺序模式"

        # 游戏标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="释义选择游戏",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#28a745")
        title_label.pack(anchor="w")

        mode_label = tk.Label(title_frame, text=f"模式：{mode_text}",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        mode_label.pack(anchor="w", pady=(5, 0))

        # 游戏状态
        stats_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        stats_frame.pack(fill="x", pady=(0, 20))

        self.meaning_streak_label = tk.Label(stats_frame, text="连续答对: 0次",
                                             font=("Microsoft YaHei", 12),
                                             bg=self.bg_color, fg=self.secondary_color)
        self.meaning_streak_label.pack(side="left", padx=20)

        self.meaning_score_label = tk.Label(stats_frame, text="总分: 0",
                                            font=("Microsoft YaHei", 12),
                                            bg=self.bg_color, fg=self.secondary_color)
        self.meaning_score_label.pack(side="left", padx=20)

        # 游戏区域
        game_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        game_card.pack(fill="both", expand=True)

        # 问题区域
        self.question_frame = tk.Frame(game_card, bg=self.card_bg)
        self.question_frame.pack(fill="both", expand=True, padx=30, pady=30)

        self.meaning_question_label = tk.Label(self.question_frame, text="点击开始按钮开始游戏",
                                               font=("Microsoft YaHei", 14),
                                               bg=self.card_bg, fg=self.secondary_color)
        self.meaning_question_label.pack(pady=(20, 30))

        # 发音按钮
        self.meaning_speak_btn = ttk.Button(self.question_frame, text="🔊 听单词发音",
                                            command=self.speak_current_game_word,
                                            style="Speak.TButton")
        self.meaning_speak_btn.pack(pady=(0, 20))
        self.meaning_speak_btn.config(state="disabled")  # 初始禁用

        # 选项按钮框架
        self.options_frame = tk.Frame(self.question_frame, bg=self.card_bg)

        # 开始按钮
        self.meaning_start_btn = ttk.Button(self.question_frame, text="开始游戏",
                                            command=self.next_meaning_question,
                                            style="Success.TButton")
        self.meaning_start_btn.pack(pady=20)

        # 结果区域
        self.meaning_result_label = tk.Label(self.content_frame, text="",
                                             font=("Microsoft YaHei", 12),
                                             bg=self.bg_color, fg=self.secondary_color)
        self.meaning_result_label.pack(pady=(20, 0))

        # 控制按钮
        control_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        control_frame.pack(fill="x", pady=(20, 0))

        back_btn = ttk.Button(control_frame, text="返回游戏选择",
                              command=self.show_game_selection,
                              style="Secondary.TButton")
        back_btn.pack()

    def next_meaning_question(self):
        """获取下一道释义选择题"""
        # 隐藏开始按钮，启用发音按钮
        self.meaning_start_btn.pack_forget()
        self.meaning_speak_btn.config(state="normal")

        # 清空选项按钮
        for widget in self.options_frame.winfo_children():
            widget.destroy()

        # 显示选项按钮框架
        self.options_frame.pack(fill="both", expand=True)

        self.meaning_result_label.config(text="")

        result = self.games.meaning_game_question()
        if result:
            question, options = result
            self.meaning_question_label.config(text=question, fg="#2c3e50")

            # 创建选项按钮
            for i, option in enumerate(options):
                btn = tk.Button(self.options_frame, text=f"{i + 1}. {option['meaning']}",
                                font=("Microsoft YaHei", 11),
                                bg="#e9ecef", fg="#495057",
                                activebackground="#dee2e6",
                                relief="solid", borderwidth=1,
                                anchor="w",
                                padx=20, pady=12)
                btn.pack(fill="x", pady=5)
                btn.config(command=lambda idx=i, b=btn: self.check_meaning_answer(idx, b))
        else:
            messagebox.showinfo("提示", "没有足够的单词进行游戏！")
            self.show_game_selection()

    def check_meaning_answer(self, choice_index, button):
        """检查释义选择游戏答案"""
        correct, message = self.games.check_meaning_answer(choice_index)

        # 更新状态
        self.meaning_streak_label.config(text=f"连续答对: {self.games.streak}次")
        self.meaning_score_label.config(text=f"总分: {self.games.score}")

        # 显示结果
        color = self.success_color if correct else self.danger_color
        self.meaning_result_label.config(text=message, fg=color)

        # 禁用所有选项按钮并高亮显示正确答案
        for widget in self.options_frame.winfo_children():
            widget.config(state="disabled")

        # 找到正确答案按钮并高亮
        correct_index = self.games.current_game['correct_index']
        correct_button = self.options_frame.winfo_children()[correct_index]
        correct_button.config(bg=self.success_color, fg="white")

        # 如果答错了，高亮错误答案
        if not correct:
            button.config(bg=self.danger_color, fg="white")

        # 禁用发音按钮
        self.meaning_speak_btn.config(state="disabled")

        # 1.5秒后自动跳转到下一题
        self.options_frame.after(1500, self.next_meaning_question)

    def start_fill_blank_game(self):
        """开始填空游戏"""
        # 每次开始游戏时创建新的游戏实例
        self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)

        self.clear_content_frame()

        # 显示当前模式
        mode_text = "随机模式" if self.game_mode == 'random' else "顺序模式"

        # 游戏标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="填空游戏",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#ffc107")
        title_label.pack(anchor="w")

        mode_label = tk.Label(title_frame, text=f"模式：{mode_text}",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        mode_label.pack(anchor="w", pady=(5, 0))

        # 游戏状态
        stats_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        stats_frame.pack(fill="x", pady=(0, 20))

        self.fill_streak_label = tk.Label(stats_frame, text="连续答对: 0次",
                                          font=("Microsoft YaHei", 12),
                                          bg=self.bg_color, fg=self.secondary_color)
        self.fill_streak_label.pack(side="left", padx=20)

        self.fill_score_label = tk.Label(stats_frame, text="总分: 0",
                                         font=("Microsoft YaHei", 12),
                                         bg=self.bg_color, fg=self.secondary_color)
        self.fill_score_label.pack(side="left", padx=20)

        # 游戏区域
        game_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        game_card.pack(fill="both", expand=True)

        # 问题区域
        question_frame = tk.Frame(game_card, bg=self.card_bg)
        question_frame.pack(fill="both", expand=True, padx=30, pady=30)

        self.fill_question_label = tk.Label(question_frame, text="点击开始按钮开始游戏",
                                            font=("Microsoft YaHei", 14),
                                            bg=self.card_bg, fg=self.secondary_color,
                                            wraplength=500)
        self.fill_question_label.pack(expand=True)

        # 答案区域
        answer_frame = tk.Frame(game_card, bg=self.card_bg)
        answer_frame.pack(fill="x", padx=30, pady=(0, 30))

        tk.Label(answer_frame, text="填入单词：",
                 font=("Microsoft YaHei", 12),
                 bg=self.card_bg).pack(side="left", padx=(0, 10))

        self.fill_answer_entry = tk.Entry(answer_frame, font=("Microsoft YaHei", 12),
                                          width=30, relief="solid", borderwidth=1)
        self.fill_answer_entry.pack(side="left", padx=(0, 15))
        self.fill_answer_entry.config(state="disabled")

        self.fill_submit_btn = ttk.Button(answer_frame, text="开始游戏",
                                          command=self.next_fill_blank_question,
                                          style="Warning.TButton")
        self.fill_submit_btn.pack(side="left", padx=(0, 10))

        # 发音按钮
        self.fill_speak_btn = ttk.Button(answer_frame, text="🔊 听发音",
                                         command=self.speak_current_game_word,
                                         style="Speak.TButton")
        self.fill_speak_btn.pack(side="left")
        self.fill_speak_btn.config(state="disabled")  # 初始禁用

        # 结果区域
        self.fill_result_label = tk.Label(self.content_frame, text="",
                                          font=("Microsoft YaHei", 12),
                                          bg=self.bg_color, fg=self.secondary_color)
        self.fill_result_label.pack(pady=(20, 0))

        # 控制按钮
        control_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        control_frame.pack(fill="x", pady=(20, 0))

        back_btn = ttk.Button(control_frame, text="返回游戏选择",
                              command=self.show_game_selection,
                              style="Secondary.TButton")
        back_btn.pack()

    def next_fill_blank_question(self):
        """获取下一道填空题"""
        # 更新按钮文本
        self.fill_submit_btn.config(text="提交答案",
                                    command=self.check_fill_blank_answer)

        # 启用答案输入框和发音按钮
        self.fill_answer_entry.config(state="normal")
        self.fill_speak_btn.config(state="normal")
        self.fill_answer_entry.delete(0, tk.END)
        self.fill_result_label.config(text="")
        self.fill_answer_entry.focus_set()

        # 绑定回车键
        self.fill_answer_entry.bind('<Return>', lambda e: self.check_fill_blank_answer())

        # 获取问题
        question = self.games.fill_blank_game_question()
        if question:
            self.fill_question_label.config(text=question, fg="#2c3e50")
        else:
            messagebox.showinfo("提示", "没有包含单词的例句！")
            self.show_game_selection()

    def check_fill_blank_answer(self):
        """检查填空游戏答案"""
        user_answer = self.fill_answer_entry.get().strip()
        if not user_answer:
            messagebox.showwarning("提示", "请输入答案！")
            self.fill_answer_entry.focus_set()
            return

        correct, message = self.games.check_fill_blank_answer(user_answer)

        # 更新状态
        self.fill_streak_label.config(text=f"连续答对: {self.games.streak}次")
        self.fill_score_label.config(text=f"总分: {self.games.score}")

        # 显示结果
        color = self.success_color if correct else self.danger_color
        self.fill_result_label.config(text=message, fg=color)

        # 禁用答案输入框和发音按钮
        self.fill_answer_entry.config(state="disabled")
        self.fill_speak_btn.config(state="disabled")

        # 如果答对了，1.5秒后自动跳转到下一题
        if correct:
            self.fill_result_label.after(1500, self.next_fill_blank_question)
        else:
            # 答错了，需要手动继续
            self.fill_submit_btn.config(text="下一题",
                                        command=self.next_fill_blank_question)

    def start_quick_review(self):
        """开始快速复习"""
        # 每次开始游戏时创建新的游戏实例
        self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)

        self.clear_content_frame()

        # 显示当前模式
        mode_text = "随机模式" if self.game_mode == 'random' else "顺序模式"

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="快速复习",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#17a2b8")
        title_label.pack(anchor="w")

        mode_label = tk.Label(title_frame, text=f"模式：{mode_text}",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        mode_label.pack(anchor="w", pady=(5, 0))

        # 设置区域
        settings_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                 relief="solid", borderwidth=1)
        settings_card.pack(fill="x", pady=(0, 20))

        settings_frame = tk.Frame(settings_card, bg=self.card_bg)
        settings_frame.pack(padx=20, pady=15)

        tk.Label(settings_frame, text="复习单词数量：",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(side="left", padx=(0, 10))

        self.review_count_var = tk.StringVar(value="5")
        review_count_spin = tk.Spinbox(settings_frame,
                                       from_=1,
                                       to=min(20, len(self.recorder.words)),
                                       textvariable=self.review_count_var,
                                       font=("Microsoft YaHei", 11),
                                       width=10)
        review_count_spin.pack(side="left", padx=(0, 15))

        start_btn = ttk.Button(settings_frame, text="开始复习",
                               command=lambda: self.start_review_session(
                                   int(self.review_count_var.get())),
                               style="Info.TButton")
        start_btn.pack(side="left")

        # 复习显示区域
        self.review_display_frame = tk.Frame(self.content_frame, bg=self.bg_color)

        # 控制按钮
        control_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        control_frame.pack(fill="x", pady=(20, 0))

        back_btn = ttk.Button(control_frame, text="返回游戏选择",
                              command=self.show_game_selection,
                              style="Secondary.TButton")
        back_btn.pack()

    def start_review_session(self, word_count):
        """开始复习会话"""
        # 隐藏设置区域
        settings_card = self.content_frame.winfo_children()[1]
        settings_card.pack_forget()

        # 显示复习区域
        self.review_display_frame.pack(fill="both", expand=True)

        # 获取复习单词
        self.review_words = self.games.get_game_words(word_count)
        self.current_review_index = 0

        # 显示第一个单词
        self.show_next_review_word()

    def show_next_review_word(self):
        """显示下一个复习单词"""
        # 清空当前显示
        for widget in self.review_display_frame.winfo_children():
            widget.destroy()

        if self.current_review_index >= len(self.review_words):
            # 复习完成
            complete_card = tk.Frame(self.review_display_frame, bg=self.card_bg,
                                     relief="solid", borderwidth=1)
            complete_card.pack(fill="both", expand=True, padx=20, pady=20)

            complete_content = tk.Frame(complete_card, bg=self.card_bg)
            complete_content.pack(expand=True)

            tk.Label(complete_content, text="🎉 复习完成！",
                     font=("Microsoft YaHei", 24, "bold"),
                     bg=self.card_bg, fg=self.success_color).pack(pady=(0, 20))

            tk.Label(complete_content,
                     text=f"已复习 {len(self.review_words)} 个单词",
                     font=("Microsoft YaHei", 16),
                     bg=self.card_bg, fg=self.secondary_color).pack(pady=(0, 30))

            restart_btn = ttk.Button(complete_content, text="重新开始",
                                     command=lambda: self.start_review_session(
                                         int(self.review_count_var.get())),
                                     style="Primary.TButton")
            restart_btn.pack(pady=(0, 10))

            back_btn = ttk.Button(complete_content, text="返回游戏选择",
                                  command=self.show_game_selection,
                                  style="Secondary.TButton")
            back_btn.pack()
            return

        # 显示当前单词
        word = self.review_words[self.current_review_index]

        # 单词卡片
        word_card = tk.Frame(self.review_display_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        word_card.pack(fill="both", expand=True, padx=20, pady=20)

        word_content = tk.Frame(word_card, bg=self.card_bg)
        word_content.pack(expand=True, padx=30, pady=30)

        # 单词和发音按钮
        word_header = tk.Frame(word_content, bg=self.card_bg)
        word_header.pack(fill="x", pady=(0, 20))

        tk.Label(word_header, text=word['word'],
                 font=("Microsoft YaHei", 32, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(side="left")

        # 发音按钮
        speak_btn = ttk.Button(word_header, text="🔊 发音",
                               command=lambda w=word['word']: self.speak_in_review(w),
                               style="Speak.TButton")
        speak_btn.pack(side="right")

        # 音标
        phonetic_text = ""
        pronunciation = word.get('pronunciation', {})
        if pronunciation:
            if pronunciation.get('phonetic'):
                phonetic_text = pronunciation['phonetic']
            elif pronunciation.get('phonetics'):
                for phonetic in pronunciation['phonetics']:
                    if phonetic.get('text'):
                        phonetic_text = phonetic['text']
                        break

        if phonetic_text:
            tk.Label(word_content, text=f"音标: {phonetic_text}",
                     font=("Microsoft YaHei", 14),
                     bg=self.card_bg, fg=self.secondary_color).pack(pady=(0, 20))

        # 释义
        tk.Label(word_content, text=word['meaning'],
                 font=("Microsoft YaHei", 18),
                 bg=self.card_bg, fg=self.secondary_color).pack(pady=(0, 30))

        # 例句（如果有）
        if word['example']:
            example_frame = tk.Frame(word_content, bg="#f8f9fa",
                                     relief="solid", borderwidth=1)
            example_frame.pack(fill="x", pady=(0, 20))

            tk.Label(example_frame, text=f"例句：{word['example']}",
                     font=("Microsoft YaHei", 12),
                     bg="#f8f9fa", fg=self.secondary_color,
                     wraplength=500, justify="left").pack(padx=15, pady=10)

        # 注释（如果有）
        if word.get('notes'):
            notes_frame = tk.Frame(word_content, bg="#f8f9fa",
                                   relief="solid", borderwidth=1)
            notes_frame.pack(fill="x", pady=(0, 20))

            tk.Label(notes_frame, text=f"注释：{word['notes']}",
                     font=("Microsoft YaHei", 11),
                     bg="#f8f9fa", fg="#6c757d",
                     wraplength=500, justify="left").pack(padx=15, pady=10)

        # 统计信息
        stats_frame = tk.Frame(word_content, bg=self.card_bg)
        stats_frame.pack(pady=(0, 30))

        mastery_stars = "★" * word['mastery_level'] + "☆" * (5 - word['mastery_level'])
        tk.Label(stats_frame, text=f"掌握程度：{mastery_stars}",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg, fg=self.secondary_color).pack(side="left", padx=10)

        tk.Label(stats_frame, text=f"复习次数：{word['review_count']}",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg, fg=self.secondary_color).pack(side="left", padx=10)

        # 进度
        tk.Label(word_content,
                 text=f"进度：{self.current_review_index + 1}/{len(self.review_words)}",
                 font=("Microsoft YaHei", 12),
                 bg=self.card_bg, fg=self.secondary_color).pack(pady=(0, 20))

        # 控制按钮
        control_frame = tk.Frame(word_content, bg=self.card_bg)
        control_frame.pack()

        if self.current_review_index < len(self.review_words) - 1:
            next_btn = ttk.Button(control_frame, text="下一个",
                                  command=lambda: self.go_to_next_review_word(),
                                  style="Primary.TButton")
            next_btn.pack()

            # 绑定回车键
            word_content.bind('<Return>', lambda e: self.go_to_next_review_word())
            word_content.focus_set()
        else:
            finish_btn = ttk.Button(control_frame, text="完成复习",
                                    command=lambda: self.go_to_next_review_word(),
                                    style="Success.TButton")
            finish_btn.pack()

    def speak_in_review(self, word):
        """在复习中朗读单词"""

        # 在新线程中执行发音，避免阻塞界面
        def speak_thread():
            success, message = self.recorder.speak_word(word)
            if success:
                self.root.after(0, lambda: self.update_status(f"正在朗读: {word}"))
            else:
                self.root.after(0, lambda: messagebox.showwarning("提示", message))

        threading.Thread(target=speak_thread, daemon=True).start()

    def go_to_next_review_word(self):
        """转到下一个复习单词"""
        self.current_review_index += 1
        self.show_next_review_word()

    def show_pronunciation_test(self):
        """显示发音测试界面"""
        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="发音测试",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        desc_label = tk.Label(title_frame,
                              text="测试文本转语音功能，确保发音功能正常工作",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        desc_label.pack(anchor="w", pady=(5, 0))

        # 测试卡片
        test_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        test_card.pack(fill="both", expand=True)

        test_content = tk.Frame(test_card, bg=self.card_bg)
        test_content.pack(expand=True, padx=30, pady=30)

        # 测试输入
        input_frame = tk.Frame(test_content, bg=self.card_bg)
        input_frame.pack(fill="x", pady=(0, 20))

        tk.Label(input_frame, text="输入要测试的文本：",
                 font=("Microsoft YaHei", 12),
                 bg=self.card_bg).pack(anchor="w", pady=(0, 10))

        self.test_text_entry = tk.Entry(input_frame, font=("Microsoft YaHei", 12),
                                        relief="solid", borderwidth=1)
        self.test_text_entry.pack(fill="x", pady=(0, 10))
        self.test_text_entry.insert(0, "Hello, this is a pronunciation test.")

        # 测试按钮
        button_frame = tk.Frame(test_content, bg=self.card_bg)
        button_frame.pack(pady=(0, 30))

        test_btn = ttk.Button(button_frame, text="🔊 测试发音",
                              command=self.test_pronunciation,
                              style="Speak.TButton")
        test_btn.pack(pady=10)

        # 状态显示
        self.test_status_label = tk.Label(test_content, text="",
                                          font=("Microsoft YaHei", 11),
                                          bg=self.card_bg, fg=self.secondary_color)
        self.test_status_label.pack()

        # 提示信息
        tips_frame = tk.Frame(test_content, bg="#f8f9fa",
                              relief="solid", borderwidth=1)
        tips_frame.pack(fill="x", pady=(20, 0))

        tips_text = "提示：\n1. 确保电脑音频设备正常工作\n2. 第一次使用可能需要初始化语音引擎\n3. 如果发音不正常，请检查系统语音设置"
        tk.Label(tips_frame, text=tips_text,
                 font=("Microsoft YaHei", 10),
                 bg="#f8f9fa", fg=self.secondary_color,
                 justify="left").pack(padx=15, pady=10)

    def test_pronunciation(self):
        """测试发音功能"""
        text = self.test_text_entry.get().strip()
        if not text:
            messagebox.showwarning("提示", "请输入要测试的文本！")
            return

        self.test_status_label.config(text="正在初始化语音引擎...", fg=self.info_color)

        # 在新线程中执行发音测试，避免阻塞界面
        def test_thread():
            try:
                # 初始化TTS引擎（如果尚未初始化）
                if not hasattr(self.recorder, 'tts_engine') or self.recorder.tts_engine is None:
                    self.recorder.init_tts_engine()

                if self.recorder.tts_engine is None:
                    self.root.after(0, lambda: self.test_status_label.config(
                        text="语音引擎初始化失败", fg=self.danger_color))
                    return

                # 测试发音
                self.root.after(0, lambda: self.test_status_label.config(
                    text="正在播放测试语音...", fg=self.success_color))

                success, message = self.recorder.speak_word(text)

                if success:
                    self.root.after(0, lambda: self.test_status_label.config(
                        text="发音测试完成！", fg=self.success_color))
                else:
                    self.root.after(0, lambda: self.test_status_label.config(
                        text=f"发音失败: {message}", fg=self.danger_color))

            except Exception as e:
                self.root.after(0, lambda: self.test_status_label.config(
                    text=f"测试出错: {str(e)}", fg=self.danger_color))

        threading.Thread(target=test_thread, daemon=True).start()

    def show_statistics(self):
        """显示学习统计"""
        if not self.recorder.current_archive:
            messagebox.showwarning("提示", "请先加载一个存档！")
            return

        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="学习统计",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        # 获取统计数据
        stats = self.recorder.get_word_stats()

        # 概览卡片
        overview_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                 relief="solid", borderwidth=1)
        overview_card.pack(fill="x", pady=(0, 20))

        tk.Label(overview_card, text="学习概览",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        # 统计卡片网格
        stats_grid = tk.Frame(overview_card, bg=self.card_bg)
        stats_grid.pack(fill="x", padx=20, pady=(0, 15))

        stat_items = [
            ("总单词数", stats['total'], "#4a6fa5"),
            ("已掌握", stats['mastered'], "#28a745"),
            ("学习中", stats['learning'], "#ffc107"),
            ("待学习", stats['total'] - stats['mastered'] - stats['learning'], "#6c757d"),
        ]

        for i, (title, value, color) in enumerate(stat_items):
            stat_card = tk.Frame(stats_grid, bg=color, relief="solid", borderwidth=1)
            stat_card.grid(row=0, column=i, padx=5, sticky="nsew")
            stats_grid.grid_columnconfigure(i, weight=1)

            tk.Label(stat_card, text=str(value),
                     font=("Microsoft YaHei", 24, "bold"),
                     bg=color, fg="white").pack(pady=(15, 5))

            tk.Label(stat_card, text=title,
                     font=("Microsoft YaHei", 11),
                     bg=color, fg="white").pack(pady=(0, 15))

        # 详细统计卡片
        detail_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        detail_card.pack(fill="both", expand=True)

        tk.Label(detail_card, text="掌握程度分布",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        if self.recorder.words:
            # 掌握程度分布
            mastery_levels = [0] * 6  # 索引0-5
            for word in self.recorder.words:
                mastery_levels[word['mastery_level']] += 1

            # 创建表格
            table_frame = tk.Frame(detail_card, bg=self.card_bg)
            table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

            # 表头
            headers = ["掌握程度", "单词数量", "百分比", "进度"]
            for col, header in enumerate(headers):
                header_label = tk.Label(table_frame, text=header,
                                        font=("Microsoft YaHei", 11, "bold"),
                                        bg=self.card_bg, fg=self.primary_color)
                header_label.grid(row=0, column=col, padx=10, pady=10, sticky="w")

            # 数据行
            for level in range(6):
                # 掌握程度
                level_label = tk.Label(table_frame, text=f"{level}/5",
                                       font=("Microsoft YaHei", 11),
                                       bg=self.card_bg, fg=self.secondary_color)
                level_label.grid(row=level + 1, column=0, padx=10, pady=8, sticky="w")

                # 数量
                count = mastery_levels[level]
                count_label = tk.Label(table_frame, text=str(count),
                                       font=("Microsoft YaHei", 11),
                                       bg=self.card_bg, fg=self.secondary_color)
                count_label.grid(row=level + 1, column=1, padx=10, pady=8, sticky="w")

                # 百分比
                percentage = (count / stats['total'] * 100) if stats['total'] > 0 else 0
                percentage_label = tk.Label(table_frame, text=f"{percentage:.1f}%",
                                            font=("Microsoft YaHei", 11),
                                            bg=self.card_bg, fg=self.secondary_color)
                percentage_label.grid(row=level + 1, column=2, padx=10, pady=8, sticky="w")

                # 进度条
                progress_frame = tk.Frame(table_frame, bg="#e9ecef",
                                          relief="solid", borderwidth=1)
                progress_frame.grid(row=level + 1, column=3, padx=10, pady=8, sticky="ew")

                if percentage > 0:
                    progress_width = min(int(percentage * 2), 200)  # 最大200像素
                    progress_bar = tk.Frame(progress_frame, bg=self.primary_color,
                                            width=progress_width, height=20)
                    progress_bar.pack(side="left")

                table_frame.grid_columnconfigure(3, weight=1)
        else:
            empty_label = tk.Label(detail_card, text="暂无单词数据",
                                   font=("Microsoft YaHei", 12),
                                   bg=self.card_bg, fg=self.secondary_color)
            empty_label.pack(pady=50)

    def save_current_archive(self):
        """手动保存当前存档"""
        if not self.recorder.current_archive:
            messagebox.showwarning("提示", "没有已加载的存档！")
            return

        success, message = self.recorder.save_archive()
        if success:
            messagebox.showinfo("成功", message)
            self.update_status(message)
        else:
            messagebox.showerror("错误", message)

    def show_import_export(self):
        """显示导入/导出界面"""
        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="数据管理",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        # 导出卡片
        export_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        export_card.pack(fill="x", pady=(0, 20))

        tk.Label(export_card, text="导出存档",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        export_content = tk.Frame(export_card, bg=self.card_bg)
        export_content.pack(fill="x", padx=20, pady=(0, 15))

        if not self.recorder.current_archive:
            tk.Label(export_content, text="请先加载一个存档！",
                     font=("Microsoft YaHei", 11),
                     bg=self.card_bg, fg=self.secondary_color).pack(pady=10)
        else:
            tk.Label(export_content, text=f"当前存档：{self.recorder.current_archive}",
                     font=("Microsoft YaHei", 11),
                     bg=self.card_bg).pack(anchor="w", pady=(0, 10))

            export_btn = ttk.Button(export_content, text="导出存档文件",
                                    command=self.export_archive_dialog,
                                    style="Primary.TButton")
            export_btn.pack(anchor="w", pady=(0, 5))

            tk.Label(export_content,
                     text="导出的存档文件可以复制到其他电脑上使用",
                     font=("Microsoft YaHei", 9),
                     bg=self.card_bg, fg=self.secondary_color).pack(anchor="w", pady=(0, 5))

        # 导入卡片
        import_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        import_card.pack(fill="x", pady=(0, 20))

        tk.Label(import_card, text="导入存档",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        import_content = tk.Frame(import_card, bg=self.card_bg)
        import_content.pack(fill="x", padx=20, pady=(0, 15))

        tk.Label(import_content,
                 text="可以从其他电脑导入存档文件",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(anchor="w", pady=(0, 10))

        import_btn = ttk.Button(import_content, text="导入存档文件",
                                command=self.import_archive_dialog,
                                style="Success.TButton")
        import_btn.pack(anchor="w", pady=(0, 5))

        # 路径信息卡片
        path_card = tk.Frame(self.content_frame, bg=self.card_bg,
                             relief="solid", borderwidth=1)
        path_card.pack(fill="both", expand=True)

        tk.Label(path_card, text="存档路径",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        path_content = tk.Frame(path_card, bg=self.card_bg)
        path_content.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        path_text = scrolledtext.ScrolledText(path_content,
                                              font=("Microsoft YaHei", 10),
                                              height=3,
                                              bg="#f8f9fa",
                                              relief="solid", borderwidth=1)
        path_text.pack(fill="both", expand=True)
        path_text.insert("1.0", self.recorder.base_path)
        path_text.config(state="disabled")

        tk.Label(path_content,
                 text="提示：将整个存档文件夹复制到其他电脑的相同位置即可共享存档",
                 font=("Microsoft YaHei", 9),
                 bg=self.card_bg, fg=self.secondary_color).pack(anchor="w", pady=(10, 0))

    def show_merge_archives(self):
        """显示合并存档界面"""
        if not self.recorder.current_archive:
            messagebox.showwarning("提示", "请先加载一个存档！")
            return

        self.clear_content_frame()

        # 标题
        title_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        title_frame.pack(fill="x", pady=(0, 20))

        title_label = tk.Label(title_frame, text="合并存档",
                               font=("Microsoft YaHei", 24, "bold"),
                               bg=self.bg_color, fg="#2c3e50")
        title_label.pack(anchor="w")

        desc_label = tk.Label(title_frame,
                              text="将多个存档中的单词合并到当前存档",
                              font=("Microsoft YaHei", 12),
                              bg=self.bg_color, fg=self.secondary_color)
        desc_label.pack(anchor="w", pady=(5, 0))

        # 当前存档信息
        current_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                relief="solid", borderwidth=1)
        current_card.pack(fill="x", pady=(0, 20))

        tk.Label(current_card, text="目标存档",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        current_content = tk.Frame(current_card, bg=self.card_bg)
        current_content.pack(fill="x", padx=20, pady=(0, 15))

        stats = self.recorder.get_word_stats()
        tk.Label(current_content, text=f"当前存档：{self.recorder.current_archive}",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg).pack(anchor="w", pady=(0, 5))

        tk.Label(current_content, text=f"单词数量：{stats['total']}",
                 font=("Microsoft YaHei", 11),
                 bg=self.card_bg, fg=self.secondary_color).pack(anchor="w")

        # 选择源存档卡片
        source_card = tk.Frame(self.content_frame, bg=self.card_bg,
                               relief="solid", borderwidth=1)
        source_card.pack(fill="both", expand=True)

        tk.Label(source_card, text="选择要合并的源存档（可多选）",
                 font=("Microsoft YaHei", 14, "bold"),
                 bg=self.card_bg, fg=self.primary_color).pack(anchor="w", padx=20, pady=(15, 10))

        source_content = tk.Frame(source_card, bg=self.card_bg)
        source_content.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # 创建列表框架
        list_container = tk.Frame(source_content, bg=self.card_bg)
        list_container.pack(fill="both", expand=True)

        # 创建滚动区域
        canvas = tk.Canvas(list_container, bg=self.card_bg, highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.card_bg)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # 添加存档项
        self.archive_checkboxes = {}
        for archive in self.archives:
            if archive != self.recorder.current_archive:  # 排除当前存档
                archive_item = tk.Frame(scrollable_frame, bg=self.card_bg)
                archive_item.pack(fill="x", pady=5)

                var = tk.BooleanVar(value=False)
                checkbox = tk.Checkbutton(archive_item, variable=var,
                                          font=("Microsoft YaHei", 11),
                                          bg=self.card_bg)
                checkbox.pack(side="left", padx=(0, 10))

                tk.Label(archive_item, text=archive,
                         font=("Microsoft YaHei", 11),
                         bg=self.card_bg, width=30, anchor="w").pack(side="left")

                self.archive_checkboxes[archive] = var

        if len(self.archive_checkboxes) == 0:
            empty_label = tk.Label(scrollable_frame, text="没有其他存档可合并",
                                   font=("Microsoft YaHei", 11),
                                   bg=self.card_bg, fg=self.secondary_color)
            empty_label.pack(pady=50)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 选项区域
        options_card = tk.Frame(self.content_frame, bg=self.card_bg,
                                relief="solid", borderwidth=1)
        options_card.pack(fill="x", pady=(20, 0))

        options_content = tk.Frame(options_card, bg=self.card_bg)
        options_content.pack(padx=20, pady=15)

        self.skip_duplicates_var = tk.BooleanVar(value=True)
        skip_checkbox = tk.Checkbutton(options_content, text="跳过重复单词",
                                       variable=self.skip_duplicates_var,
                                       font=("Microsoft YaHei", 11),
                                       bg=self.card_bg)
        skip_checkbox.pack(anchor="w", pady=(0, 10))

        tk.Label(options_content,
                 text="提示：如果勾选，合并时会跳过当前存档中已存在的单词",
                 font=("Microsoft YaHei", 9),
                 bg=self.card_bg, fg=self.secondary_color).pack(anchor="w")

        # 操作按钮
        button_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        button_frame.pack(fill="x", pady=(20, 0))

        merge_btn = ttk.Button(button_frame, text="开始合并",
                               command=self.perform_merge,
                               style="Primary.TButton")
        merge_btn.pack(side="left", padx=(0, 10))

        back_btn = ttk.Button(button_frame, text="返回",
                              command=self.show_archive_management,
                              style="Secondary.TButton")
        back_btn.pack(side="left")

    def perform_merge(self):
        """执行合并存档操作"""
        # 获取选中的存档
        selected_archives = []
        for archive, var in self.archive_checkboxes.items():
            if var.get():
                selected_archives.append(archive)

        if not selected_archives:
            messagebox.showwarning("提示", "请至少选择一个要合并的存档！")
            return

        # 确认合并
        confirm_msg = f"确定要将以下存档合并到 '{self.recorder.current_archive}' 吗？\n\n"
        confirm_msg += "\n".join(selected_archives)

        if not messagebox.askyesno("确认合并", confirm_msg):
            return

        # 执行合并
        success, message = self.recorder.merge_archives(
            self.recorder.current_archive,
            selected_archives,
            self.skip_duplicates_var.get()
        )

        if success:
            messagebox.showinfo("成功", message)
            # 重新加载当前存档以更新数据
            self.recorder.load_archive(self.recorder.current_archive)
            # 重新创建游戏实例
            self.games = WordGames(self.recorder.words, self.game_mode, self.recorder)
            self.update_status(message)
            self.show_merge_archives()  # 刷新界面
        else:
            messagebox.showerror("错误", message)

    def export_archive_dialog(self):
        """导出存档对话框"""
        if not self.recorder.current_archive:
            messagebox.showwarning("提示", "请先加载一个存档！")
            return

        # 保存当前存档
        self.recorder.save_archive()

        # 创建默认文件名
        default_filename = f"{self.recorder.current_archive}_backup.json"
        default_path = os.path.join(self.recorder.base_path, default_filename)

        # 询问保存位置
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON文件", "*.json"), ("所有文件", "*.*")],
            initialfile=default_filename,
            initialdir=os.path.dirname(default_path)
        )

        if file_path:
            success, message = self.recorder.export_archive(file_path)
            if success:
                messagebox.showinfo("成功", message)
                self.update_status("存档导出成功")
            else:
                messagebox.showerror("错误", message)

    def import_archive_dialog(self):
        """导入存档对话框"""
        # 询问导入文件
        file_path = filedialog.askopenfilename(
            defaultextension=".json",
            filetypes=[("JSON文件", "*.json"), ("所有文件", "*.*")]
        )

        if file_path:
            # 询问存档名称
            import_window = tk.Toplevel(self.root)
            import_window.title("导入存档")
            import_window.geometry("400x250")
            import_window.configure(bg=self.bg_color)
            import_window.transient(self.root)

            # 标题
            title_label = tk.Label(import_window, text="导入存档",
                                   font=("Microsoft YaHei", 16, "bold"),
                                   bg=self.bg_color, fg=self.primary_color)
            title_label.pack(pady=(20, 10))

            # 表单
            form_frame = tk.Frame(import_window, bg=self.bg_color)
            form_frame.pack(fill="x", padx=30, pady=10)

            tk.Label(form_frame, text="存档名称：",
                     font=("Microsoft YaHei", 11),
                     bg=self.bg_color).pack(anchor="w", pady=(0, 5))

            archive_name_var = tk.StringVar(value=os.path.basename(file_path).replace('.json', ''))
            archive_name_entry = tk.Entry(form_frame, textvariable=archive_name_var,
                                          font=("Microsoft YaHei", 11),
                                          relief="solid", borderwidth=1)
            archive_name_entry.pack(fill="x", pady=(0, 15))
            archive_name_entry.focus_set()

            # 按钮区域
            button_frame = tk.Frame(import_window, bg=self.bg_color)
            button_frame.pack(pady=20)

            def do_import():
                archive_name = archive_name_var.get().strip()
                if not archive_name:
                    messagebox.showwarning("提示", "请输入存档名称！")
                    return

                success, message = self.recorder.import_archive(file_path, archive_name)
                if success:
                    messagebox.showinfo("成功", message)
                    self.update_status("存档导入成功")
                    import_window.destroy()
                    self.show_archive_management()  # 刷新存档列表
                else:
                    messagebox.showerror("错误", message)

            import_btn = ttk.Button(button_frame, text="导入",
                                    command=do_import,
                                    style="Primary.TButton")
            import_btn.pack(side="left", padx=5)

            cancel_btn = ttk.Button(button_frame, text="取消",
                                    command=import_window.destroy,
                                    style="Secondary.TButton")
            cancel_btn.pack(side="left", padx=5)

            # 绑定回车键
            archive_name_entry.bind('<Return>', lambda e: do_import())

    def show_help(self):
        """显示使用帮助"""
        help_window = tk.Toplevel(self.root)
        help_window.title("使用帮助 - 发音增强版")
        help_window.geometry("650x550")
        help_window.configure(bg=self.bg_color)
        help_window.transient(self.root)

        # 标题
        title_label = tk.Label(help_window, text="使用帮助 - 发音增强版",
                               font=("Microsoft YaHei", 18, "bold"),
                               bg=self.bg_color, fg=self.primary_color)
        title_label.pack(pady=(20, 10))

        # 帮助内容
        help_text = tk.Frame(help_window, bg=self.bg_color)
        help_text.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        text_widget = scrolledtext.ScrolledText(help_text, wrap="word",
                                                font=("Microsoft YaHei", 11),
                                                bg="white", fg="#495057",
                                                height=20, padx=20, pady=20)
        text_widget.pack(fill="both", expand=True)

        help_content = """
英语单词背诵助手使用指南 - 发音增强版

一、发音功能说明
1. 自动获取发音
   - 添加单词时自动从Free Dictionary API查询发音信息
   - 包括音标、在线音频链接等
   - 无需手动输入发音数据

2. 一键朗读功能
   - 在单词列表界面点击"朗读选中单词"按钮
   - 在游戏界面点击"🔊 听发音"按钮
   - 支持离线TTS朗读和在线音频播放

3. 发音测试
   - 侧边栏新增"发音测试"功能
   - 可测试文本转语音功能是否正常
   - 支持自定义测试文本

二、新增功能详解
1. 单词列表界面
   - 新增"音标"列，显示单词的标准音标
   - 新增"朗读选中单词"按钮
   - 新增"更新发音信息"按钮（可重新查询发音）

2. 游戏界面
   - 拼写游戏：显示单词音标，增加发音按钮
   - 释义选择游戏：显示单词音标，增加发音按钮
   - 填空游戏：显示单词音标，增加发音按钮
   - 快速复习：显示单词音标，增加发音按钮

3. 编辑单词界面
   - 显示当前单词的发音信息
   - 可测试单词发音
   - 可更新发音信息

三、发音技术方案
1. 发音数据来源
   - Free Dictionary API（免费在线词典API）
   - 提供音标和音频链接
   - 支持离线使用（TTS引擎）

2. 本地朗读引擎
   - 使用pyttsx3文本转语音库
   - 支持Windows、macOS、Linux系统
   - 可调整语速和音量

3. 在线音频播放
   - 优先使用在线音频发音（质量更好）
   - 如果在线音频不可用，自动切换到TTS朗读
   - 支持.mp3格式音频播放

四、使用注意事项
1. 网络连接
   - 首次添加单词需要网络连接以获取发音
   - 更新发音信息也需要网络连接
   - 离线状态下仍可使用TTS朗读

2. 音频播放
   - 确保电脑音频设备正常工作
   - 首次使用可能需要系统权限
   - 如果发音不正常，请使用"发音测试"功能检查

3. 发音质量
   - 在线音频发音质量较好
   - TTS发音质量取决于系统语音引擎
   - 可调整语速改善听感

五、常见问题
1. 发音按钮灰色不可用？
   - 确保已选择单词或正在游戏过程中
   - 检查音频设备是否正常

2. 无法获取发音信息？
   - 检查网络连接
   - 单词可能不在词典中（尝试更新发音）

3. 发音声音太小？
   - 调整系统音量
   - 在"发音测试"中可调整TTS音量

祝您学习进步！
        """

        text_widget.insert("1.0", help_content)
        text_widget.config(state="disabled")

        # 关闭按钮
        close_btn = ttk.Button(help_window, text="关闭",
                               command=help_window.destroy,
                               style="Secondary.TButton")
        close_btn.pack(pady=(0, 20))

    def exit_program(self):
        """退出程序"""
        if messagebox.askyesno("确认退出", "确定要退出程序吗？\n\n所有数据已自动保存。"):
            # 退出前自动保存当前存档
            if self.recorder.current_archive and self.recorder.words:
                self.recorder.auto_save_archive()
            self.root.destroy()


def main():
    root = tk.Tk()
    app = WordLearningApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()