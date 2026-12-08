import argparse
from pathlib import Path
from PIL import Image, ImageOps

def convert(source,destination,width):
    if width<1 or width>10000: raise ValueError("Width out of range")
    if destination.exists(): raise FileExistsError(destination)
    with Image.open(source) as im:
        im=ImageOps.exif_transpose(im)
        im.thumbnail((width,width))
        if destination.suffix.lower() in (".jpg",".jpeg"):
            bg=Image.new("RGB",im.size,"white")
            rgba=im.convert("RGBA")
            bg.paste(rgba,mask=rgba.getchannel("A"))
            im=bg
        with destination.open("xb") as f:
            im.save(f,format={".jpg":"JPEG",".jpeg":"JPEG",".png":"PNG",".webp":"WEBP"}[destination.suffix.lower()])
def main():
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--width",type=int,default=1280);p.add_argument("--format",choices=["png","jpg","webp"],default="webp")
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    for f in sorted(a.source.iterdir()):
        if f.is_file() and f.suffix.lower() in (".png",".jpg",".jpeg",".webp"):
            convert(f,a.output/(f.stem+"."+a.format),a.width)
if __name__=="__main__": main()
