#include <iostream>
#include <cmath>
#include <string>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
string mode=argc>1?argv[1]:"android"; const int W=360,H=640;
for(int f=0;f<144;f++){
cout<<"P6\n"<<W<<" "<<H<<"\n255\n";
double t=f/24.0, a=sin(t*1.5)*0.22;
for(int y=0;y<H;y++)for(int x=0;x<W;x++){
double X=x-W/2.,Y=y-H/2.,u=X*cos(a)-Y*sin(a),v=X*sin(a)+Y*cos(a);
int r=12+int(12*(1-y/double(H))),g=19,b=40+int(25*(1-y/double(H)));
auto paint=[&](int R,int G,int B){r=R;g=G;b=B;};
double ring=hypot(X,Y);
if(abs(ring-145-8*sin(t*2))<1.5)paint(30,85,120);
if(mode=="android"){
if(abs(u-7)<83&&abs(v-7)<155)paint(12,40,66);
if(abs(u)<83&&abs(v)<155)paint(120,180,210);
if(abs(u)<76&&abs(v)<148)paint(18,32,55);
for(int k=0;k<5;k++){double yy=v+100-k*48;if(abs(yy)<15&&abs(u)<63)paint(38,65,91);if(abs(yy)<9&&abs(u-43)<13)paint(30,200,150);if(abs(yy)<3&&abs(u+20)<25)paint(170,200,230);}
if(hypot(u-43,v+100-int(t*1.0)%5*48)<12+5*sin(t*5))paint(240,220,110);
}else if(mode=="ai"){
if(abs(u)<95&&abs(v)<80)paint(75,150,190);
if(abs(u)<85&&abs(v)<68)paint(25,45,75);
if(hypot(u-35,v+12)<13||hypot(u+35,v+12)<13)paint(90,245,255);
if(abs(v-30)<4&&abs(u)<35)paint(100,200,240);
for(int k=0;k<8;k++){double q=k*0.785+t*.6;if(hypot(X-145*cos(q),Y-145*sin(q))<8)paint(80,220,255);}
}else{
double z=abs(u);if(v>-100&&v<115&&z<min(105.,(115-v)*.75))paint(35,160,150);
if(v>-87&&v<90&&z<min(88.,(100-v)*.70))paint(18,60,80);
if(abs(u)<37&&v>-5&&v<55)paint(245,185,65);
if(v<0&&v>-52&&abs(hypot(u,v+4)-29)<7)paint(245,185,65);
if(hypot(u,v-20)<6)paint(25,40,65);
}
unsigned char p[3]={(unsigned char)r,(unsigned char)g,(unsigned char)b};cout.write((char*)p,3);
}}}
