#pip install opencv-python，我已在终端下好了
#pip install pdf2image
#pip install pymupdf，我已在终端下好了
import fitz
import cv2
import numpy as np

# 读取pdf文件为拼图成品扫描图,转化为hsv,去除白边,映射为正方形

pdf_path="./TemplateGenerate/puzzle.pdf"# 此处为pdf文件路径
doc = fitz.open(pdf_path)
page=doc[0]
zoom = 5
mat = fitz.Matrix(zoom, zoom)
# 渲染
pix = page.get_pixmap(matrix=mat)
# 转 numpy
img = np.frombuffer(
    pix.samples,
    dtype=np.uint8
)


# RGB图片
img = img.reshape(
    pix.height,
    pix.width,
    pix.n
)
# 如果有alpha通道
if pix.n == 4:
    img = cv2.cvtColor(
        img,
        cv2.COLOR_RGBA2RGB
    )


#print(img.shape)
from pathlib import Path

save_path = Path(__file__).parent / "template_raw.png"


cv2.imwrite(
    str(save_path),
    cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
)