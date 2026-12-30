import matplotlib.pyplot as p
from matplotlib.ticker import FuncFormatter
f=p.figure(figsize=(12,6.3),facecolor='#102840')
def text(x,y,s,size,c='white',w='normal'): f.text(x,y,s,color=c,fontsize=size,weight=w)
text(.07,.89,'CASPIAN RETAIL     /     E-COMMERCE ANALYTICS                                     2025 vs 2024',13,'#68ded0','bold')
text(.07,.755,'Sales grew 15.7%. Contribution fell 32%.',31,'white','bold')
text(.07,.665,'Paid social accounted for 97.4% of the decline in contribution.',18,'#cedde9')
a=f.add_axes([.23,.225,.68,.36],facecolor='none')
a.axvline(0,color='#b1c4d5',lw=1)
for i,(name,v) in enumerate(zip(['Search','Direct','Paid social'],[6187,-9270.05,-114089.7])):
 c='#68ded0' if v>0 else '#ff9d81'
 a.barh(i,v,color=c,height=.48)
 a.text(-159000,i,name,va='center',color='white',size=15)
 a.text(v+(2200 if v>0 else -2200),i,f'{v:+,.0f}',color=c,ha='left' if v>0 else 'right',va='center',size=14,weight='bold')
a.set_xlim(-130000,22000);a.axis('off')
text(.07,.145,'Annual change in contribution by channel, AZN  ·  Rounded to the nearest manat',12,'#bed1df')
text(.07,.056,'Jamal Huseynli     /     Portfolio project     /     Synthetic order data',12,'#68ded0')
f.savefig('Channels.png',dpi=125)
