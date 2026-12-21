from PIL import Image, ImageDraw
import sys
def sheet(names,out,cols=4,cell=700):
    ims=[Image.open(f'final5/{n}.png').convert('RGB') for n in names]
    rows=(len(ims)+cols-1)//cols; S=Image.new('RGB',(cols*cell,rows*cell),(240,240,238))
    for k,im in enumerate(ims):
        im.thumbnail((cell,cell)); S.paste(im,((k%cols)*cell+(cell-im.width)//2,(k//cols)*cell+(cell-im.height)//2))
    S.save(out)
for c in ['bubu','dudu']:
    sheet([f'{c}_{v}' for v in ['front','f34L','f34R','left','right','back','top']]+([f'{c}_closeup_mat']),f'final5/sheet_{c}.png')
sheet(['bubu_closeup_mat','bubu_closeup_mu','bubu_closeup_non','bubu_closeup_ao','bubu_closeup_thatlung',
       'dudu_closeup_mat','dudu_closeup_dau','dudu_closeup_sung','dudu_closeup_ao','dudu_closeup_thatlung','dudu_closeup_daytrangtri'],'final5/sheet_closeups.png',cols=4)
