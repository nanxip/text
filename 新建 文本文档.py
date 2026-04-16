# import warnings
#
# warnings.filterwarnings("ignore")
# import jieba
# import imageio
# from wordcloud import WordCloud
#
# # ====================== 1. 停用词表（过滤无关词，核心配置） ======================
# # 过滤掉地址、通用词、非情感类冗余词，只保留情感相关内容
# stop_words = {
#     # 你之前出现的冗余词
#     "上海", "上海市", "黄浦区", "马当路", "有限公司", "专区", "中心", "地址",
#     "电话", "用户", "第", "全部", "发现", "探索", "C座", "B2", "业务", "自营",
#     "资格证书", "合作", "通知", "更多", "图文",
#     # 通用无意义停用词（中文常用）
#     "的", "了", "是", "在", "和", "有", "我", "你", "他", "她", "它", "们",
#     "个", "一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
#     "为", "以", "与", "从", "到", "对", "于", "等", "及", "或", "而",
#     "可以", "能够", "已经", "正在", "没有", "不是", "非常", "很", "太"
# }
#
# # ====================== 2. 情感主题核心文本（直接用，也可自己补充） ======================
# emotion_text = """
# 喜欢 心动 浪漫 温柔 甜蜜 幸福 陪伴 告白 恋爱 暗恋 思念 牵挂 开心 快乐
# 温暖 治愈 安全感 偏爱 例外 专属 心动 crush 双向奔赴 热恋 初恋 暧昧 心动
# 难过 委屈 遗憾 错过 告别 失恋 心碎 伤感 emo 孤独 迷茫 焦虑 不安 难过
# 治愈 鼓励 勇气 成长 释怀 放下 和解 自愈 温暖 陪伴 鼓励 加油 希望 未来
# """
#
# # ====================== 3. 分词 + 过滤停用词 ======================
# # 分词
# words = jieba.lcut(emotion_text)
# # 过滤：只保留不在停用词表、长度>1的有效词
# filtered_words = [word for word in words if word not in stop_words and len(word) > 1]
# filtered_text = " ".join(filtered_words)
#
#
# # ====================== 4. 生成情感主题词云（自定义形状） ======================
# def create_emotion_wordcloud(text, mask_img="mask.png", output="emotion_wordcloud.png"):
#     # 加载爱心/自定义形状蒙版
#     mask = imageio.imread(mask_img)
#
#     # 词云配置（情感主题专属配色+样式）
#     wc = WordCloud(
#         font_path="simhei.ttf",  # Windows 黑体，Mac 替换为 /System/Library/Fonts/PingFang.ttc
#         background_color="white",
#         mask=mask,
#         contour_width=2,
#         contour_color="#FF69B4",  # 粉色描边，适配情感主题
#         max_words=200,
#         width=1000,
#         height=1000,
#         scale=2,  # 高清输出
#         colormap="RdPu"  # 粉紫渐变配色，适配情感主题
#     )
#
#     wc.generate(text)
#     wc.to_file(output)
#     print(f"✅ 情感主题词云已生成：{output}")
#     print(f"✅ 已过滤 {len(words) - len(filtered_words)} 个无关词，只保留情感核心词")
#
#
# # ====================== 5. 一键运行 ======================
# if __name__ == "__main__":
#     create_emotion_wordcloud(filtered_text)

import warnings
import jieba
import imageio
from wordcloud import WordCloud

warnings.filterwarnings("ignore")
# 停用词：过滤掉没用的通用词
stop_words = {
    "上海", "上海市", "黄浦区", "马当路", "有限公司", "地址", "电话", "中心",
    "的", "了", "是", "在", "和", "有", "我", "你", "他", "她", "个", "一",
    "可以", "已经", "正在", "不是", "非常", "很", "太", "更多", "发现"
}

# ====================== 主题：情感问题 ======================
text = """
情感问题 失恋 分手 冷战 吵架 失望 难过 委屈 内耗 纠结 患得患失
没安全感 忽冷忽热 冷暴力 猜忌 多疑 放不下 忘不了 失眠 焦虑
迷茫 心累 疲惫 受伤 心碎 卑微 讨好 失望透顶 想离开 舍不得
复合 挽回 犹豫 痛苦 挣扎 情绪失控 胡思乱想 自我怀疑 不被爱
孤独 沉默 疏远 冷淡 失望 遗憾 错的人 爱而不得 精神内耗
"""

# 分词并过滤
words = jieba.lcut(text)
filtered = [w for w in words if w not in stop_words and len(w) > 1]
final_text = " ".join(filtered)

# 生成词云
def make_wordcloud(text, mask_img="mask.png"):
    mask = imageio.imread(mask_img)
    wc = WordCloud(
        font_path="simhei.ttf",
        background_color="white",
        mask=mask,
        contour_width=1,
        contour_color="#FF4444",
        colormap="Reds",
        max_words=120
    )
    wc.generate(text)
    wc.to_file("情感问题词云.png")
    print("✅ 已生成：情感问题词云.png")

if __name__ == "__main__":
    make_wordcloud(final_text)