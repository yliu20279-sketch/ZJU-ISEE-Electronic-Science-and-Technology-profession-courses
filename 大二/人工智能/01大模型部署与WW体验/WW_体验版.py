import tkinter as tk
from tkinter import messagebox, ttk
import random
import heapq

class WumpusWorld:
    # ==========================================
    # 1. 初始化阶段 (Initialization)
    # ==========================================
    def __init__(self, root):
        """ 初始化游戏主窗口和全局配置 """
        self.root = root
        self.root.title("Welcome to Wumpus World!")
        
        # 角色定义：当前仅保留人类玩家模式
        self.role_display_map = {"人类玩家": "Human"}
        self.current_role_name = tk.StringVar(value="人类玩家")
        
        # 搜索算法列表（虽然目前是人类模式，但保留了底层支持以便扩展）
        self.algo_list = ["广度优先 (BFS)", "深度优先 (DFS)", "一致代价 (UCS)", "贪心搜索 (Greedy)", "A* 搜索"]
        self.current_algo = tk.StringVar(value="A* 搜索")
        
        self.kb_map = {}      # 知识库：存储地图格子的安全状态和概率信息
        self.pit_prob = 0.2   # 黑洞出现的初始先验概率
        
        # 主容器布局
        self.main_container = tk.Frame(self.root, bg="#1a1a1a")
        self.main_container.pack(padx=10, pady=10)
        
        self.setup_ui()       # 初始化界面组件
        self.init_game()      # 初始化游戏数据（怪兽、金子、陷阱位置）
        
        # 默认隐藏 AI 相关的 UI 组件
        self.algo_label.pack_forget()
        self.algo_menu.pack_forget()
        self.run_btn.pack_forget()

    # ==========================================
    # 2. 界面构建 (UI Layout)
    # ==========================================
    def setup_ui(self):
        """ 构建游戏左侧画布（地图）和右侧控制面板 """
        # 左侧 400x400 游戏画布
        self.canvas = tk.Canvas(self.main_container, width=400, height=400, bg="#1a1a1a", highlightthickness=1, highlightbackground="#444")
        self.canvas.pack(side="left", padx=10)
        
        # 右侧操作面板
        self.right_panel = tk.Frame(self.main_container, bg="#333", width=200)
        self.right_panel.pack(side="right", fill="y", padx=5)
        
        # 角色显示区
        tk.Label(self.right_panel, text="[ 当前角色 ]", fg="#aaa", bg="#333", font=("微软雅黑", 9)).pack(pady=(10,0))
        tk.Label(self.right_panel, text="人类玩家", fg="white", bg="#333", font=("微软雅黑", 10, "bold")).pack(pady=5)
        
        # 搜索算法占位符（处于隐藏状态）
        self.algo_label = tk.Label(self.right_panel, text="[ 搜索算法 ]", fg="#aaa", bg="#333", font=("微软雅黑", 9))
        self.algo_menu = ttk.Combobox(self.right_panel, textvariable=self.current_algo, 
                                     values=self.algo_list, state="readonly", width=12)

        # 代价（分数）统计
        self.turn_label = tk.Label(self.right_panel, text="当前代价: 0", fg="white", bg="#333", font=("微软雅黑", 10))
        self.turn_label.pack(pady=10)
        
        # 实时感知信息显示
        tk.Label(self.right_panel, text="[ 当前感知 ]", fg="#aaa", bg="#333", font=("微软雅黑", 9)).pack()
        self.info_label = tk.Label(self.right_panel, text="无", font=("微软雅黑", 10, "bold"), fg="#fccb90", bg="#333", wraplength=150)
        self.info_label.pack(pady=5)

        tk.Label(self.right_panel, text="----------", fg="#444", bg="#333").pack()
        
        # AI 执行按钮（处于隐藏状态）
        self.run_btn = tk.Button(self.right_panel, text="执行AI决策(单步)", command=self.run_ai, 
                                bg="#cccccc", fg="#8B0000", font=("微软雅黑", 10, "bold"), 
                                activebackground="#eeeeee", cursor="hand2", relief="flat", pady=10)

        # 重置按钮
        self.reset_btn = tk.Button(self.right_panel, text="重新开始游戏", command=self.reset_game, 
                                 bg="#cccccc", fg="#8B0000", font=("微软雅黑", 10, "bold"), 
                                 activebackground="#eeeeee", cursor="hand2", relief="flat", pady=10)
        self.reset_btn.pack(pady=5, padx=10, fill="x")
        
        # 系统状态提示（页脚）
        self.status_label = tk.Label(self.right_panel, text="系统就绪", font=("微软雅黑", 9), fg="#00f2fe", bg="#333", wraplength=150)
        self.status_label.pack(side="bottom", pady=10)

        # 绑定键盘方向键
        for key in ["<Up>", "<Down>", "<Left>", "<Right>"]:
            self.root.bind(key, lambda e, k=key: self.human_key_handler(k))

    # ==========================================
    # 3. 游戏核心逻辑 (Game Engine)
    # ==========================================
    def init_game(self):
        """ 随机初始化所有实体位置和游戏状态 """
        random.seed() # 使用随机种子确保每次重置地图不同
        
        # 随机分配“泥地”位置，要求不在起点 [0,0]
        mud_candidates = [[x, y] for x in range(4) for y in range(4) if [x, y] != [0, 0]]
        self.mud_pos = random.choice(mud_candidates)
            
        self.player_pos = [0, 0] # 玩家起始位置
        self.has_gold = False    # 是否持有金子
        self.visited = set([(0, 0)]) # 已探索过的坐标集合
        self.game_over = False   # 游戏是否结束标志位
        self.show_all = False    # 是否揭开迷雾（游戏结束时开启）
        self.turn_count = 0      # 累计代价
        
        # 初始化 4x4 网格知识库
        self.kb_map = {(x, y): {"safe": False, "p_pit": self.pit_prob, "p_wumpus": 1/15} for x in range(4) for y in range(4)}
        
        # 随机放置怪兽(Wumpus)、金子(Gold)和陷阱(Pit)
        coords = [(x, y) for x in range(4) for y in range(4) if (x,y) != (0,0)]
        random.shuffle(coords)
        self.wumpus_pos = list(coords.pop())
        self.gold_pos = list(coords.pop()) 
        self.pit_pos = [list(coords.pop())] 
        
        self.update_kb()    # 根据当前位置更新初始知识库
        self.update_board() # 渲染地图

    def reset_game(self):
        """ 重置游戏到初始状态 """
        self.init_game()
        self.turn_label.config(text="当前代价: 0")
        self.status_label.config(text="局面已重置...", fg="#00ff00")
        self.root.focus_force() # 确保键盘焦点在主窗口

    def move(self, dx, dy):
        """ 处理玩家移动逻辑 """
        if self.game_over: return False
        nx, ny = self.player_pos[0] + dx, self.player_pos[1] + dy
        
        # 边界检测
        if 0 <= nx < 4 and 0 <= ny < 4:
            # 代价计算：进入泥地代价为 5，普通格子为 1
            cost = 5 if [nx, ny] == self.mud_pos else 1
            self.turn_count += cost
            self.turn_label.config(text=f"当前代价: {self.turn_count}")
            
            self.player_pos = [nx, ny]
            self.visited.add((nx, ny))
            
            # 如果带着金子，金子随玩家移动
            if self.has_gold: self.gold_pos = [nx, ny]
            
            self.update_kb()    # 移动后感知新环境
            self.update_board() # 更新渲染
            return True
        return False

    def human_key_handler(self, key):
        """ 键盘事件中转 """
        d = {"<Up>": (0, 1), "<Down>": (0, -1), "<Left>": (-1, 0), "<Right>": (1, 0)}
        if self.move(*d[key]):
            # 移动成功后，稍微延迟检测胜负，提升视觉连续性
            self.root.after(50, self.check_state)

    def check_state(self):
        """ 检查当前位置触发的事件（死亡或胜利） """
        px, py = self.player_pos
        if [px, py] == self.wumpus_pos: 
            self.trigger_end("💀 你被怪兽吃掉了！")
        elif [px, py] in self.pit_pos: 
            self.trigger_end("🕳️ 你掉进了黑洞！")
        elif [px, py] == self.gold_pos and not self.has_gold:
            self.has_gold = True
            self.status_label.config(text="拿到金子了！", fg="#FFD700")
            self.update_board()
        elif self.has_gold and [px, py] == [0, 0]: 
            self.trigger_end("🏆 成功带回金子！")

    def trigger_end(self, msg):
        """ 游戏结束处理 """
        self.game_over = True
        self.show_all = True # 揭示全图
        self.update_board()
        self.root.update() 
        messagebox.showinfo("游戏结束", f"{msg}\n最终代价: {self.turn_count}")
        self.reset_game()

    def run_ai(self):
        """ AI 执行占位函数 """
        pass

    def get_adjacent(self, x, y):
        """ 获取指定格子的上下左右邻居坐标 """
        return [(x+dx, y+dy) for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)] if 0<=x+dx<4 and 0<=y+dy<4]

    def update_kb(self):
        """ 简易知识库更新：基于当前感知推理相邻格子的安全性 """
        px, py = self.player_pos
        percepts = self.get_percepts(px, py)
        
        # 当前所在的格子绝对安全
        self.kb_map[(px, py)]["p_pit"], self.kb_map[(px, py)]["p_wumpus"] = 0.0, 0.0
        self.kb_map[(px, py)]["safe"] = True
        
        adj = self.get_adjacent(px, py)
        # 如果没有“微风”，则周围格子都没有陷阱
        if "微风" not in percepts:
            for nx, ny in adj: self.kb_map[(nx, ny)]["p_pit"] = 0.0
        # 如果没有“臭气”，则周围格子都没有怪兽
        if "臭气" not in percepts:
            for nx, ny in adj: self.kb_map[(nx, ny)]["p_wumpus"] = 0.0
            
        # 标记确定安全的格子
        for (x, y) in self.kb_map:
            if self.kb_map[(x, y)]["p_pit"] == 0.0 and self.kb_map[(x, y)]["p_wumpus"] == 0.0:
                self.kb_map[(x, y)]["safe"] = True

    def update_board(self):
        """ 刷新画布渲染 """
        self.canvas.delete("all")
        cs = 100 # 每个格子的大小 (Grid size)
        
        for i in range(4):
            for j in range(4):
                # 坐标变换：Canvas 坐标 (0,0) 在左上角，游戏坐标 (0,0) 在左下角
                x1, y1 = i*cs, (3-j)*cs
                
                # 只显示探索过的格子，游戏结束时显示全部
                if (i, j) in self.visited or self.show_all:
                    # 泥地显示土黄色，普通格子显示深灰色，未探索区域深红
                    bg = "#3d3d1a" if [i, j] == self.mud_pos else ("#2d2d2d" if (i, j) in self.visited else "#3d1a1a")
                    self.canvas.create_rectangle(x1, y1, x1+cs, y1+cs, fill=bg, outline="#444")
                    
                    # 泥地右上角标
                    if [i, j] == self.mud_pos: 
                        self.canvas.create_text(x1+85, y1+15, text="泥", fill="orange", font=("Arial", 8))
                    
                    # 绘制怪兽和陷阱
                    if [i, j] == self.wumpus_pos: self.draw_wumpus(x1, y1)
                    elif [i, j] in self.pit_pos: self.draw_pit(x1, y1)
                    
                    # 绘制金子
                    if [i, j] == self.gold_pos:
                        self.canvas.create_text(x1+50, y1+50, text="💰", font=("微软雅黑", 28))
                else:
                    # 迷雾区域
                    self.canvas.create_rectangle(x1, y1, x1+cs, y1+cs, fill="#121212", outline="#222")
                
                # 绘制玩家（蓝色圆圈）
                if [i, j] == self.player_pos:
                    self.canvas.create_oval(x1+25, y1+25, x1+75, y1+75, outline="#00f2fe", width=4)
        
        # 更新右侧感知文本
        cp = self.get_percepts(*self.player_pos)
        self.info_label.config(text=' | '.join(cp) if cp else "无")

    def draw_wumpus(self, x, y): 
        """ 绘制怪兽图标 """
        self.canvas.create_oval(x+20, y+30, x+80, y+90, fill="#7cfc00", outline="#55a500", width=2)
    
    def draw_pit(self, x, y): 
        """ 绘制陷阱图标 """
        self.canvas.create_oval(x+25, y+25, x+75, y+75, fill="black", outline="#4b0082", width=2)

    def get_percepts(self, x, y):
        """ 获取指定位置的物理感知环境（臭气、微风、闪光、土味） """
        p = []
        # 曼哈顿距离为1即为相邻
        if abs(x-self.wumpus_pos[0]) + abs(y-self.wumpus_pos[1]) == 1: p.append("臭气")
        if any(abs(x-pit[0]) + abs(y-pit[1]) == 1 for pit in self.pit_pos): p.append("微风")
        if [x, y] == self.gold_pos and not self.has_gold: p.append("闪光")
        # 泥地感知：土味
        if abs(x - self.mud_pos[0]) + abs(y - self.mud_pos[1]) == 1: p.append("土味")
        return p

# ==========================================
# 4. 程序入口 (Main Entry)
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    root.resizable(False, False) # 禁止拉伸窗口
    
    # 窗口居中计算逻辑
    root.update_idletasks()
    w, h = 640, 420
    x, y = (root.winfo_screenwidth() // 2) - (w // 2), (root.winfo_screenheight() // 2) - (h // 2)
    root.geometry(f"+{x}+{y}")
    
    game = WumpusWorld(root)
    root.mainloop()