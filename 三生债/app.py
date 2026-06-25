import streamlit as st
import time
import random
from datetime import datetime, timedelta

# ===== 页面配置 =====
st.set_page_config(page_title="三生债 · 暗夜论坛", layout="centered", initial_sidebar_state="expanded")

# ===== 增强版诡异风格CSS =====
hide_streamlit_style = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Creepster&display=swap');
    
    .stApp {
        background-color: #0a0a0a;
        background-image: 
            radial-gradient(ellipse at 20% 50%, #1a0a0a 0%, #0a0a0a 70%),
            repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,255,65,0.03) 2px, rgba(0,255,65,0.03) 4px);
    }
    
    /* ===== 增强坏屏幕标题 ===== */
    .glitch-title {
        font-family: 'Creepster', 'Courier New', monospace;
        font-size: 5.5rem !important;
        font-weight: 900;
        text-align: center;
        color: #00ff41;
        text-shadow: 
            0 0 10px #00ff41,
            0 0 20px #00ff41,
            0 0 40px #00ff41,
            0 0 80px #00ff41,
            0 0 120px rgba(0,255,65,0.3);
        position: relative;
        animation: glitch 3s infinite;
        letter-spacing: 15px;
        margin: 10px 0;
        padding: 20px;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .glitch-title:hover {
        transform: scale(1.05);
        text-shadow: 0 0 20px #00ff41, 0 0 40px #00ff41, 0 0 80px #00ff41, 0 0 160px #00ff41;
    }
    
    @keyframes glitch {
        0%, 100% { transform: translate(0); text-shadow: 0 0 10px #00ff41, 0 0 20px #00ff41, 0 0 40px #00ff41; }
        2% { transform: translate(-2px, 1px); text-shadow: 2px 0 red, -2px 0 blue, 0 0 10px #00ff41; }
        4% { transform: translate(3px, -2px); text-shadow: -3px 0 cyan, 3px 0 magenta, 0 0 20px #00ff41; }
        6% { transform: translate(0); text-shadow: 0 0 10px #00ff41, 0 0 20px #00ff41, 0 0 40px #00ff41; }
        8% { transform: translate(-4px, 2px); text-shadow: 4px 0 red, -4px 0 blue, 0 0 30px #00ff41; }
        10% { transform: translate(0); }
        15% { transform: translate(2px, -1px); text-shadow: -2px 0 cyan, 2px 0 magenta, 0 0 20px #00ff41; }
        17% { transform: translate(0); }
    }
    
    /* 脉冲光晕 */
    .glitch-title::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0,255,65,0.1) 0%, transparent 70%);
        animation: pulse-glow 2s infinite;
        z-index: -1;
    }
    
    @keyframes pulse-glow {
        0%, 100% { opacity: 0.3; transform: scale(1); }
        50% { opacity: 0.8; transform: scale(1.2); }
    }
    
    .glitch-subtitle {
        font-family: 'Courier New', monospace;
        font-size: 1.1rem;
        text-align: center;
        color: #4d884d;
        animation: subtitle-flicker 0.5s infinite alternate;
        margin-top: -15px;
        margin-bottom: 30px;
        letter-spacing: 5px;
    }
    
    @keyframes subtitle-flicker {
        0% { opacity: 0.8; text-shadow: 0 0 5px #004d00; }
        100% { opacity: 0.3; text-shadow: 0 0 10px #00ff41; }
    }
    
    /* 滚动公告 */
    .scrolling-text {
        background: rgba(0,20,0,0.8);
        border: 1px solid #00ff41;
        padding: 8px;
        margin: 10px 0;
        overflow: hidden;
        white-space: nowrap;
        font-family: 'Courier New', monospace;
        color: #00ff41;
        font-size: 0.9rem;
        box-shadow: 0 0 20px rgba(0,255,65,0.1);
    }
    
    .scrolling-text span {
        display: inline-block;
        animation: scroll-text 20s linear infinite;
        padding-left: 100%;
    }
    
    @keyframes scroll-text {
        0% { transform: translateX(0); }
        100% { transform: translateX(-200%); }
    }
    
    /* 帖子卡片增强 */
    .post-card {
        background: linear-gradient(135deg, rgba(0,20,0,0.7), rgba(10,10,10,0.9));
        border: 1px solid #00ff41;
        border-radius: 0px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 0 25px rgba(0,255,65,0.05);
        transition: all 0.5s;
        position: relative;
        overflow: hidden;
    }

  .post-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0,255,65,0.03) 0%, transparent 70%);
        animation: card-glow 4s infinite;
        pointer-events: none;
    }
    
    @keyframes card-glow {
        0%, 100% { transform: rotate(0deg); }
        50% { transform: rotate(180deg); }
    }
  
    
    .post-card:hover {
        box-shadow: 0 0 50px rgba(0,255,65,0.15);
        border-color: #00ff88;
        transform: translateY(-2px);
    }
    
    .post-title {
        color: #00ff41 !important;
        text-shadow: 0 0 15px #00ff41, 0 0 30px rgba(0,255,65,0.2);
        font-size: 1.3em;
        margin-bottom: 5px;
        font-weight: bold;
        letter-spacing: 2px;
    }
    
    /* 评论区样式 */
    .comment-box {
        background: rgba(0,20,0,0.3);
        padding: 10px 15px;
        margin: 8px 0;
        border-left: 3px solid #00ff41;
        border-radius: 0px;
        transition: all 0.3s;
        font-family: 'Courier New', monospace;
        animation: comment-appear 0.5s ease-out;
    }
    
    @keyframes comment-appear {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .comment-box:hover {
        background: rgba(0,40,0,0.4);
        border-left-color: #00ff88;
        padding-left: 20px;
    }
    
    /* 其他增强 */
    .stButton button {
        background-color: rgba(0,20,0,0.8) !important;
        color: #00ff41 !important;
        border: 2px solid #00ff41 !important;
        border-radius: 0px !important;
        font-family: "Courier New", monospace;
        box-shadow: 0 0 10px rgba(0,255,65,0.1);
        transition: all 0.3s;
        letter-spacing: 2px;
    }
    
    .stButton button:hover {
        background-color: #00ff41 !important;
        color: #0a0a0a !important;
        box-shadow: 0 0 30px #00ff41, 0 0 60px rgba(0,255,65,0.2);
        transform: scale(1.05);
    }
    
    /* 自定义滚动条 */
    ::-webkit-scrollbar {
        width: 10px;
        background: #0a0a0a;
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(to bottom, #00ff41, #004d00);
        border-radius: 0px;
    }

    ::-webkit-scrollbar-track {
        background: #0a0a0a;
        border-left: 1px solid #004d00;
    }
    
    /* 闪烁光标 */
    .cursor-blink {
        display: inline-block;
        width: 10px;
        height: 20px;
        background: #00ff41;
        animation: blink 1s infinite;
        margin-left: 5px;
    }
    
    @keyframes blink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0; }
    }
    
    /* 末日倒计时 */
    .doom-counter {
        font-family: 'Courier New', monospace;
        color: #ff0000;
        text-shadow: 0 0 20px #ff0000;
        text-align: center;
        padding: 10px;
        border: 1px solid #ff0000;
        background: rgba(255,0,0,0.05);
        margin: 10px 0;
    }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ===== 坏屏幕标题 =====
st.markdown("""
    <div style="text-align: center;">
        <div class="screen-glitch-line" style="height:2px;background:#00ff41;opacity:0.3;animation:line-move 0.1s infinite;margin:5px 0;"></div>
        <h1 class="glitch-title" id="glitchTitle">三生债</h1>
        <div class="screen-glitch-line" style="height:2px;background:#00ff41;opacity:0.3;animation:line-move 0.1s infinite reverse;margin:5px 0;"></div>
        <p class="glitch-subtitle"> 嘘，不要让祂听见了 · 在黑暗中低语</p>
    </div>
""", unsafe_allow_html=True)

# ===== 滚动公告 =====
scrolling_messages = [
    " 因果循环，报应不爽 · 每一句话都会在黑暗中回响",
    " 今夜，三生债的钟声再次敲响...",
    " 有人在看着你 · 祂在每一个评论背后",
    " 你发布的每一句话，都是命运的签文",
    " 暗夜论坛 · 灵魂的交易所"
]
st.markdown(f"""
    <div class="scrolling-text">
        <span>{' · '.join(scrolling_messages)}</span>
    </div>
""", unsafe_allow_html=True)

# ===== 初始化 session_state =====
if "posts" not in st.session_state:
    # 添加一些示例帖子
    st.session_state.posts = [
        {
            "title": " 今夜，我听到了墙里的哭声",
            "content": "凌晨三点，我确信墙里有人在哭泣。不是风声，不是管道，是清晰的、压抑的啜泣声。我贴耳倾听，那声音说... '你欠我的'",
            "likes": 7,
            "comments": ["**夜行者**: 我也听到过，别回应祂", "**影中人**: 祂在索债..."],
            "time": (datetime.now() - timedelta(hours=3)).strftime("%Y-%m-%d %H:%M"),
            "author": "迷途者",
            "tags": ["灵异", "深夜"]
        },
        {
            "title": " 三生石的第三道裂痕",
            "content": "今天我又去了三生石前。石头上的裂痕比昨天多了一道。守石人说，每道裂痕代表一个被遗忘的承诺。我数了数，刚好是你离开的天数。",
            "likes": 12,
            "comments": ["**断肠人**: 有些债，三生三世都还不清", "**望月者**: 石头的记忆比人长久"],
            "time": (datetime.now() - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M"),
            "author": "寻石者",
            "tags": ["三生石", "承诺"]
        }
    ]
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "visited" not in st.session_state:
    st.session_state.visited = 0
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "show_doom" not in st.session_state:
    st.session_state.show_doom = False

st.session_state.visited += 1

# ===== 侧边栏 =====
with st.sidebar:
    st.markdown("##  行者")
    user_name = st.text_input("你的名字", value=st.session_state.user_name, placeholder="留下你的印记...")
    if user_name:
        st.session_state.user_name = user_name
        st.success(f"欢迎归来，{user_name}")
        # 随机触发神秘事件
        if random.random() < 0.1 and st.session_state.visited > 1:
            st.warning(" 你感受到有人在背后注视着你...")
    
    st.markdown("---")
    st.markdown("##  因果统计")
    total_posts = len(st.session_state.posts)
    total_comments = sum(len(p["comments"]) for p in st.session_state.posts)
    total_likes = sum(p["likes"] for p in st.session_state.posts)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(" 帖子", total_posts)
        st.metric(" 点赞", total_likes)
    with col2:
        st.metric(" 评论", total_comments)
        st.metric(" 访问", st.session_state.visited)
    
    st.markdown("---")
    st.markdown("###  神秘开关")
    if st.button(" 预见末日"):
        st.session_state.show_doom = not st.session_state.show_doom
        if st.session_state.show_doom:
            st.success(" 倒计时开始...")
        else:
            st.info(" 末日被隐藏了")
    
    if st.session_state.show_doom:
        remaining = random.randint(7, 30)
        st.markdown(f"""
            <div class="doom-counter">
                 世界将在 {remaining} 天后终结<br>
                <span style="font-size:0.8rem;color:#4d884d;">(这只是个玩笑... 对吧？)</span>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🧭 导航")
    if st.button(" 刷新世界"):
        st.rerun()
    if st.button(" 清除一切"):
        if st.session_state.posts:
            st.session_state.posts = []
            st.success(" 世界被清空了... 你后悔了吗？")
            time.sleep(1)
            st.rerun()

# ===== 标签页 =====
tab1, tab2 = st.tabs([" 帖子列表", " 发布新帖"])

# ===== Tab 1: 帖子列表 =====
with tab1:
    if st.session_state.posts:
        sort_option = st.selectbox(
            "排序方式",
            ["最新发布", "最热点赞", "最多评论", "最旧发布"],
            key="sort"
        )
        
        sorted_posts = st.session_state.posts.copy()
        if sort_option == "最新发布":
            sorted_posts = sorted_posts[::-1]
        elif sort_option == "最热点赞":
            sorted_posts.sort(key=lambda x: x["likes"], reverse=True)
        elif sort_option == "最多评论":
            sorted_posts.sort(key=lambda x: len(x["comments"]), reverse=True)
        elif sort_option == "最旧发布":
            pass
        
        st.markdown("---")
        
        for idx, post in enumerate(sorted_posts):
            original_idx = st.session_state.posts.index(post)
            
            st.markdown(f"""
                <div class="post-card">
                    <div class="post-title"> {post['title']}</div>
                    <div style="color:#b3ffb3;margin:10px 0;">{post['content']}</div>
                    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;">
                        <span class="meta-text"> {post.get('author', '匿名行者')} ·  {post.get('time', '未知时刻')}</span>
                        <span class="meta-text"> {', '.join(post.get('tags', ['无标签']))}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                if st.button(f" {post['likes']}", key=f"like_{original_idx}"):
                    st.session_state.posts[original_idx]['likes'] += 1
                    # 点赞触发小彩蛋
                    if random.random() < 0.05:
                        st.toast(" 你听到了锁链拖地的声音...")
                    st.rerun()
            
            with col2:
                if st.session_state.user_name:
                    if st.button(" 删除", key=f"del_{original_idx}"):
                        st.session_state.posts.pop(original_idx)
                        st.success(" 一个故事消失了...")
                        time.sleep(0.5)
                        st.rerun()
            
            with col3:
                # 随机标签彩蛋
                if "tags" in post and "三生债" in post["tags"]:
                    st.caption(" 三生石印记")
            
            with st.expander(f" 评论 ({len(post['comments'])})", expanded=False):
                if post["comments"]:
                    for comment in post["comments"]:
                        st.markdown(f"<div class='comment-box'> {comment}</div>", unsafe_allow_html=True)
                else:
                    st.write(" 还没有评论，留下你的声音吧...")
    
                
                st.markdown("---")
                new_comment = st.text_input(
                    "写下你的评论",
                    key=f"cmt_{original_idx}",
                    placeholder="在此留言...",
                    label_visibility="collapsed"
                )
                col_send1, col_send2 = st.columns([1, 4])
                with col_send1:
                    if st.button("发送 ✦", key=f"send_{original_idx}"):
                        if new_comment:
                            if st.session_state.user_name:
                                comment_with_name = f"**{st.session_state.user_name}**: {new_comment}"
                            else:
                                comment_with_name = f"**匿名行者**: {new_comment}"
                            st.session_state.posts[original_idx]['comments'].append(comment_with_name)
                            st.success(" 你的声音在黑暗中回荡...")
                            time.sleep(0.3)
                            st.rerun()
                        else:
                            st.warning("评论不能为空")
    else:
        st.info(" 世界一片寂静，快来发布第一个帖子吧...")

# ===== Tab 2: 发布新帖 =====
with tab2:
    with st.form(key="new_post", clear_on_submit=True):
        st.subheader(" 要一起去探险吗")
        st.markdown("在黑暗中留下你的故事...")
        
        title = st.text_input("标题", placeholder="给帖子起个名字...")
        content = st.text_area("内容", placeholder="写下你的故事...", height=150)
        
        tags = st.multiselect(
            " 标签 (可选)",
            ["灵异", "三生石", "深夜", "承诺", "记忆", "因果", "轮回", "暗夜"],
            help="选择与你的帖子相关的标签"
        )
        
        col_submit1, col_submit2 = st.columns([1, 4])
        with col_submit1:
            submitted = st.form_submit_button("发布 ✦")
        
        if submitted:
            if not title or not content:
                st.warning("标题和内容都不能为空")
            else:
                author = st.session_state.user_name if st.session_state.user_name else "匿名行者"
                
                # 神秘事件
                mysterious_events = [
                    "你感觉到有什么东西在黑暗中微笑...",
                    "发布的一瞬间，灯光闪烁了一下...",
                    "你听到远处传来一声叹息...",
                    "有什么东西在你背后低语：'很好...'",
                    "你的文字在屏幕上跳动了一下..."
                ]
                
                st.session_state.posts.append({
                    "title": title,
                    "content": content,
                    "likes": 0,
                    "comments": [],
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "author": author,
                    "tags": tags if tags else ["无标签"]
                })
                
                st.success(f" 帖子发布成功！{author}的债又多了一笔...")
                st.info(random.choice(mysterious_events))
                time.sleep(1)
                st.rerun()

# ===== 底部 =====
st.markdown("---")
col_foot1, col_foot2, col_foot3 = st.columns(3)
with col_foot1:
    st.caption(" 三生债 · 暗夜论坛")
with col_foot2:
    st.caption(" 因果循环，报应不爽")
with col_foot3:
    st.caption(f" 在线人数: {random.randint(1, 13)}")

# ===== 自动执行JavaScript小彩蛋 =====
st.markdown("""
    <script>
    // 标题点击彩蛋
    document.getElementById('glitchTitle').addEventListener('click', function() {
        this.style.transform = 'scale(0.95)';
        setTimeout(() => {
            this.style.transform = 'scale(1)';
        }, 200);
        alert(' 你触碰了三生债的禁忌...');
    });
    </script>
""", unsafe_allow_html=True)
