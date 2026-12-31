// 真人跑步一圈（CMU 02_03）：u＝第幾圈，k＝哪一欄（0~2 手、3~5 肘、6 胸扭、7 歪、8 上下、9 大腿、10 小腿）
import RM from './runmove.json';
export const rq=(u,k)=>{const n=RM.length,x=((u%1)+1)%1*n,i=x|0,f=x-i,a=RM[(i+n-1)%n][k],b=RM[i][k],c=RM[(i+1)%n][k],d=RM[(i+2)%n][k];return(b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a))))/1000};
