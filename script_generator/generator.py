def generate_script(context):
    try:
        if not context or len(context) < 2:
            return "请输入有效的场景描述"

        script = f"""
欢迎来到本次直播！
场景：{context}
今天我们将带来最精彩的操作与解说，感谢大家的支持与关注！
记得点赞、关注、评论，我们一起享受电竞的魅力！
        """
        return script.strip()
    except:
        return "文案生成失败"