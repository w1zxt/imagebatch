from app import convert
from PIL import Image
def test_resize(tmp_path):
    a=tmp_path/"a.png"; b=tmp_path/"b.webp"
    Image.new("RGB",(200,100)).save(a)
    convert(a,b,100)
    with Image.open(b) as im: assert im.size==(100,50)
    assert a.exists()
