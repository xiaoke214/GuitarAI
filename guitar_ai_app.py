import streamlit as st
from pathlib import Path
import tempfile
import shutil
from guitar_ai.audio import prepare_audio, analyze_audio
from guitar_ai.tab import make_tab_preview

st.set_page_config(page_title="Guitar AI｜智能吉他扒谱助手", page_icon="🎸", layout="wide")
st.title("🎸 Guitar AI")
st.caption("智能吉他扒谱助手 · V1.0 原型")

with st.sidebar:
    st.header("制谱设置")
    mode = st.radio("选择制谱类型", ["指弹谱", "弹唱谱"])
    tuning = st.selectbox("调弦方式", ["标准调弦 EADGBE"], index=0)
    st.info("本版本以原曲还原为优先目标。")

st.subheader("1. 上传歌曲")
uploaded = st.file_uploader("支持 MP3、MP4、WAV、M4A、FLAC", type=["mp3", "mp4", "wav", "m4a", "flac"])

if uploaded:
    st.audio(uploaded)
    st.subheader("2. 音乐分析")
    if st.button("开始分析", type="primary"):
        workdir = Path(tempfile.mkdtemp(prefix="guitar_ai_"))
        try:
            suffix = Path(uploaded.name).suffix.lower()
            source = workdir / f"source{suffix}"
            source.write_bytes(uploaded.getvalue())
            with st.spinner("正在准备音频……"):
                audio_path = prepare_audio(source, workdir)
            with st.spinner("正在分析节奏、调性和和弦线索……"):
                result = analyze_audio(audio_path)
            st.success("基础音频分析完成")
            c1, c2, c3 = st.columns(3)
            c1.metric("估计速度", f'{result["tempo"]:.1f} BPM' if result["tempo"] else "未识别")
            c2.metric("估计调性", result["key"])
            c3.metric("音频时长", f'{result["duration"]:.1f} 秒')
            st.markdown("#### 和弦线索（初步估计）")
            st.caption("这是基于整体音频色度特征的粗略估计，不等于逐小节准确扒谱。")
            st.write(" · ".join(result["chords"]) if result["chords"] else "暂未得到可靠和弦线索")
            st.subheader("3. 六线谱预览")
            st.warning("当前版本已打通文件上传、音频解码和基础音乐分析。完整多音符转录、逐小节和弦定位、真实指法优化尚未接入，因此不会把示意 TAB 当成歌曲的真实扒谱结果。")
            st.code(make_tab_preview(mode), language="text")
            st.download_button(
                "下载本次分析摘要",
                data=(f'模式：{mode}\n调弦：{tuning}\n速度：{result["tempo"]}\n调性：{result["key"]}\n和弦线索：{", ".join(result["chords"])}\n').encode("utf-8"),
                file_name="guitar_ai_analysis.txt", mime="text/plain")
        except Exception as e:
            st.error(f"处理失败：{e}")
            st.info("请确认软件文件完整，并检查音频文件是否有效。")
        finally:
            shutil.rmtree(workdir, ignore_errors=True)
else:
    st.info("请先上传一首歌曲。选择指弹谱或弹唱谱后，点击‘开始分析’。")

st.divider()
st.caption("Guitar AI V1.0 原型｜后续将接入高精度音符转录与可编辑六线谱引擎。")
