import matplotlib.pyplot as plt
import io
from datetime import datetime

def visualize_data(data, ts, var_name):
    fig, ax = plt.subplots()
    ax.plot(ts, data, marker='o', color='b')
    ax.set_title(str(var_name))

    # X축 자동 tick 위치 가져오기
    fig.canvas.draw()  # tick이 계산되도록 먼저 draw
    ticks = ax.get_xticks()

    # 해당 위치들을 시간 문자열로 변환
    formatted_labels = [datetime.fromtimestamp(t / 1000).strftime('%m/%d %H:%M') for t in ticks]
    ax.set_xticklabels(formatted_labels, rotation=45, ha='right', fontsize=8)

    ax.set_xlabel('Time')
    ax.set_ylabel('Value')

    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png')
    buf.seek(0)
    return buf
