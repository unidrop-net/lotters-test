import cv2, numpy as np, sys
gen_p, ref_p, out_p = sys.argv[1:4]; mh = float(sys.argv[4]) if len(sys.argv) > 4 else .62; mw = float(sys.argv[5]) if len(sys.argv) > 5 else .8
g = cv2.imread(gen_p); r = cv2.imread(ref_p)
g = cv2.resize(g, (r.shape[1], r.shape[0]), interpolation=cv2.INTER_AREA)
def prep(x, s):
    x = cv2.cvtColor(cv2.resize(x, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx = cv2.Sobel(x, cv2.CV_32F, 1, 0); gy = cv2.Sobel(x, cv2.CV_32F, 0, 1)
    return cv2.GaussianBlur(np.sqrt(gx*gx+gy*gy), (0,0), 2)
W = np.eye(3, dtype=np.float32)
for s in (.125, .25, .5):
    a, b = prep(g, s), prep(r, s)
    mask = np.zeros(b.shape, np.uint8); mask[:int(b.shape[0]*mh), :int(b.shape[1]*mw)] = 255
    S = np.diag([s, s, 1]).astype(np.float32); Ws = S @ W @ np.linalg.inv(S)
    try:
        cc, Ws = cv2.findTransformECC(b, a, Ws.astype(np.float32), cv2.MOTION_HOMOGRAPHY, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), mask, 5)
    except cv2.error as e: print('ecc fail', s); break
    W = np.linalg.inv(S) @ Ws @ S; print(s, 'cc %.3f' % cc)
print(np.round(W, 5))
w = cv2.warpPerspective(g, W.astype(np.float64), (r.shape[1], r.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101)
v = cv2.warpPerspective(np.full(g.shape[:2], 255, np.uint8), W.astype(np.float64), (r.shape[1], r.shape[0]), flags=cv2.INTER_NEAREST + cv2.WARP_INVERSE_MAP)
H_ = r.shape[0]; rows = np.where((v[:, :int(r.shape[1]*.85)] == 0).mean(axis=1) > .5)[0]; rows = rows[rows > H_ * .6]
if len(rows):  # fehlender Streifen unten (Rasen): Rasen von weiter oben versetzt einkopieren, weich überblendet
    gap = H_ - rows.min() + 8; f = 90; y0 = H_ - gap - f; src = w[y0 - gap - f + f: y0 - gap - f + f + gap + f].astype(np.float32) if False else w[y0 - gap: H_ - gap].astype(np.float32)
    XS = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    if XS: src[:, :XS] = src[:, 2 * XS - 1:XS - 1:-1]
    a = np.clip(np.arange(gap + f) / f, 0, 1)[:, None, None]; w[y0:] = (w[y0:].astype(np.float32) * (1 - a) + src * a).astype(np.uint8); print('bottom gap filled', gap)
cv2.imwrite(out_p, w)
b = cv2.addWeighted(w, .5, r, .5, 0); cv2.imwrite(out_p.replace('.png', '_blend.jpg'), cv2.resize(b, (1280, 800)))
