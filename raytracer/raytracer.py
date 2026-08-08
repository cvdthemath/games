import pygame, sys, os, importlib#, cProfile, pstats
if getattr(sys, "frozen", False): BASE_DIR=os.path.dirname(sys.executable)
else: BASE_DIR=os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
pygame.init()
pygame.font.init()
pygame.mixer.init()
w=pygame.display.set_mode((800, 600), pygame.RESIZABLE)
pygame.display.set_caption("raytracer")
clock=pygame.time.Clock()
running=True
font=pygame.font.SysFont(None, 60)
from linearalg import *
currentscene="testscene"
getobjects=importlib.import_module(f"scenes.{currentscene}.objects")
objects=getobjects.objects()
getvalues=importlib.import_module(f"scenes.{currentscene}.values")
values=getvalues.values()
cameramatrix4=values.get("camera", posmatrix(0, 0, 0))*posmatrix(0, 0, -1)
cameramatrix4inverse=cameramatrix4.inverse()
def renderfromcameraspace(resx, resy):
    def makepixelray(px, py, width, height):
        screenx=(px+0.5)/width
        screeny=(py+0.5)/height
        screenx=screenx*2-1
        screeny=1-screeny*2
        screenx*=aspectratio
        direction=vector3(screenx*1.2, screeny*1.2, 1)
        return ray(vector3(0, 0, 0), direction)
    aspectratio=w.get_width()/w.get_height()
    surface=pygame.Surface((resx, resy))
    pixels=pygame.PixelArray(surface)
    surface.lock()
    for obj in objects:
        obj.inversematrix4=obj.matrix4.inverse()
        obj.totaltransform=obj.inversematrix4*cameramatrix4
        obj.inversetotaltransform=cameramatrix4inverse*obj.matrix4
    for py in range(resy):
        for px in range(resx):
            worldray=makepixelray(px, py, resx, resy)
            closestdistance=None
            closestcolor=(0, 0, 0)
            for obj in objects:
                if obj.type=="complex":
                    localray=obj.totaltransform*worldray
                    hit=obj.intersect(localray)
                    if hit is None: continue
                    t, color=hit
                    distance=(obj.inversetotaltransform*(t*vector3to4(localray.direction, 0))).magnitude()
                elif obj.type=="flat":
                    localray=obj.totaltransform*worldray
                    if localray.direction.z==0: continue
                    t=-localray.origin.z/localray.direction.z
                    if t<=0: continue
                    distance=(obj.inversetotaltransform*(t*vector3to4(localray.direction, 0))).magnitude()
                    localpos=localray.origin+localray.direction*t
                    backface=localray.direction.z<0
                    color=obj.intersect2(vector2(localpos.x, localpos.y), backface)
                    if color is None: continue
                else: continue
                if distance>0 and (closestdistance is None or distance<closestdistance):
                    closestdistance=distance
                    closestcolor=color
            if closestdistance is not None:
                showncolor=(min(max(closestcolor[0]*(shade:=2.5/closestdistance), 0), 255), min(max(closestcolor[1]*shade, 0), 255), min(max(closestcolor[2]*shade, 0), 255))
            else: showncolor=(0, 0, 0)
            pixels[px, py]=showncolor
    surface.unlock()
    surface=pygame.transform.scale(surface, (w.get_width(), w.get_height()))
    w.blit(surface, (0, 0))
renderfromcameraspace(200, 150)
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    #renderfromcameraspace(42, 32)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()