import sys, numpy as np, cv2, onnxruntime as ort
src, out, w, blend = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
img = cv2.imread(src)[:,:,::-1].astype(np.float32)
lm = np.float32([[470,276],[590,273],[530,335],[480,390],[583,387]])
tpl = np.float32([[192.98,239.94],[318.90,240.19],[256.63,314.02],[201.26,371.41],[313.09,371.15]])
M,_ = cv2.estimateAffinePartial2D(lm, tpl, method=cv2.LMEDS)
face = cv2.warpAffine(img, M, (512,512), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
x = ((face/255.0-0.5)/0.5).transpose(2,0,1)[None].astype(np.float32)
s = ort.InferenceSession('/tmp/claude-0/s/316143371650/scratchpad/cf/codeformer.onnx', providers=['CPUExecutionProvider'])
y = s.run(['output'], {'input':x, 'weight':np.array(w,dtype=np.float64)})[0][0]
y = np.clip((y.transpose(1,2,0)*0.5+0.5)*255,0,255)
cv2.imwrite(out.replace('.png','-512.png'), y[:,:,::-1].astype(np.uint8))
# feathered mask in template space: ellipse over face
m = np.zeros((512,512),np.float32)
cv2.ellipse(m,(256,290),(175,215),0,0,360,1,-1)
m = cv2.GaussianBlur(m,(0,0),28)
Mi = cv2.invertAffineTransform(M)
H,W = img.shape[:2]
back = cv2.warpAffine(y, Mi, (W,H), flags=cv2.INTER_CUBIC)
mb = cv2.warpAffine(m, Mi, (W,H))[...,None]*blend
res = img*(1-mb)+back*mb
yo=cv2.cvtColor(img.astype(np.uint8),cv2.COLOR_RGB2YCrCb).astype(np.float32); yr=cv2.cvtColor(np.clip(res,0,255).astype(np.uint8),cv2.COLOR_RGB2YCrCb).astype(np.float32); yr[...,1:]=yo[...,1:]; res=cv2.cvtColor(yr.astype(np.uint8),cv2.COLOR_YCrCb2RGB).astype(np.float32)
cv2.imwrite(out, np.clip(res,0,255)[:,:,::-1].astype(np.uint8))
