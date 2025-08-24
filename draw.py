import plotly.graph_objects as go
import numpy as np

# --- 1. 数据准备 (和之前一样) ---

# 生成从 -10 到 10 的 400 个点
x = np.linspace(-10, 10, 400)

# 计算二次函数的 y 值: y = x² + 2x + 1
y = x**2 + 2*x + 1

# --- 2. 使用 Plotly 创建交互式图表 ---

# 创建一个 Figure 对象
fig = go.Figure()

# 添加一条“散点/线”轨迹 (Scatter trace)
fig.add_trace(go.Scatter(
    x=x, 
    y=y,
    mode='lines',  # 我们想要的是一条线
    name='y = x² + 2x + 1', # 图例名称
    # 这部分是关键！自定义悬停时显示的文本格式
    hovertemplate = '<b>坐标点</b><br><br>' +
                    'X: %{x:.2f}<br>' + # 显示 x 值，保留两位小数
                    'Y: %{y:.2f}' +    # 显示 y 值，保留两位小数
                    '<extra></extra>', # <extra> 用来隐藏额外出现的图例名称
))

# --- 3. 美化图表布局 ---

fig.update_layout(
    title='交互式函数图像: y = x² + 2x + 1',
    xaxis_title='X轴',
    yaxis_title='Y轴',
    # 你可以添加更多布局设置，比如字体、颜色等
)

# --- 4. 显示图表 ---

# 这会在你的默认浏览器中打开一个新的标签页来显示这个交互式图表
fig.show()