#include "STC15Fxxxx.h"
#include <MP3.h>
#include "uart.h"

#define	RX1_Lenth		10			//串口接收缓冲长度
#define	RX2_Lenth		10			//串口接收缓冲长度

/*************	本地变量声明	**************/
uchar RX_Lenth = 0 ;  uchar RX_Lenth2 = 0;
uchar idata RX1_Buffer[RX1_Lenth];	//接收缓冲
uchar RX1_Cnt = 0;	                //接收计数

bit RX_finish = 0 ;    bit RX2_finish = 0;           //接收完成标志
bit	B_TX1_Busy = 0;	                  //发送忙标志
bit receive_1frame_end = 0 ; bit receive_2frame_end = 0 ;
xdata uchar RX_DATA[10] ;           //接收缓冲区，最大10字节
xdata uchar RX2_DATA[10];

uchar	idata RX2_Buffer[RX2_Lenth];	//接收缓冲
uchar	TX2_Cnt;	//发送计数
uchar	RX2_Cnt;	//接收计数
bit	B_TX2_Busy;	//发送忙标志


xdata uchar MP3Data1[5] = {0X7E,0X03,0X01,0X02,0XEF};  //播放
xdata uchar MP3Data2[5] = {0X7E,0X03,0X03,0X00,0XEF};  //下一曲
xdata uchar MP3Data3[6] = {0X7E,0X04,0X33,0X01,0X36,0XEF};  //文件夹循环
xdata uchar MP3Data4[5] = {0X7E,0X03,0X0E,0X0D,0XEF};  //停止播放
xdata uchar MP3Data5[5] = {0X7E,0X03,0X04,0X07,0XEF};  // 后退1首
xdata uchar MP3Data6[5] = {0X7E,0X03,0X05,0X06,0XEF};  //音量增加
xdata uchar MP3Data7[5] = {0X7E,0X03,0X06,0X05,0XEF};  //音量减小
xdata uchar MP3Data8[6] = {0X7E,0X04,0X35,0X00,0X31,0XEF};  //U盘
xdata uchar MP3Data9[6] = {0X7E,0X04,0X35,0X01,0X30,0XEF};  //TF
xdata uchar MP3Dataa[6] = {0X7E,0X04,0X34,0X01,0X31,0XEF};  //下一文件夹循环
xdata uchar MP3Datab[6] = {0X7E,0X04,0X34,0X00,0X30,0XEF};  //上一文件夹循环
xdata uchar MP3Datac[6] = {0X7E,0X04,0X33,0X02,0X35,0XEF};  //上一文件夹循


xdata uchar MP3Data11[7] = {0X7E,0X05,0X44,0X00,0X01,0X40,0XEF};  //播放曲目1
xdata uchar MP3Data12[7] = {0X7E,0X05,0X44,0X00,0X02,0X43,0XEF};  //播放曲目2
xdata uchar MP3Data13[7] = {0X7E,0X05,0X44,0X00,0X03,0X42,0XEF};  //播放曲目3
xdata uchar MP3Data14[7] = {0X7E,0X05,0X44,0X00,0X04,0X45,0XEF};  //播放曲目4
xdata uchar MP3Data15[7] = {0X7E,0X05,0X44,0X00,0X05,0X44,0XEF};  //播放曲目5
xdata uchar MP3Data16[7] = {0X7E,0X05,0X44,0X00,0X06,0X47,0XEF};  //播放曲目6
xdata uchar MP3Data17[7] = {0X7E,0X05,0X44,0X00,0X07,0X46,0XEF};  //播放曲目7
xdata uchar MP3Data18[7] = {0X7E,0X05,0X44,0X00,0X08,0X49,0XEF};  //播放曲目8
xdata uchar MP3Data19[7] = {0X7E,0X05,0X44,0X00,0X09,0X48,0XEF};  //播放曲目9
xdata uchar MP3Data20[7] = {0X7E,0X05,0X44,0X00,0X0A,0X4B,0XEF};  //播放曲目10
xdata uchar MP3Data21[7] = {0X7E,0X05,0X44,0X00,0X0B,0X4A,0XEF};  //播放曲目11
xdata uchar MP3Data22[7] = {0X7E,0X05,0X44,0X00,0X0C,0X4D,0XEF};  //播放曲目12
xdata uchar MP3Data23[7] = {0X7E,0X05,0X44,0X00,0X0D,0X4C,0XEF};  //播放曲目13
xdata uchar MP3Data24[7] = {0X7E,0X05,0X44,0X00,0X0E,0X4F,0XEF};  //播放曲目14
xdata uchar MP3Data25[7] = {0X7E,0X05,0X44,0X00,0X0F,0X4E,0XEF};  //播放曲目15
xdata uchar MP3Data42[7] = {0X7E,0X05,0X42,0X02,0X01,0X44,0XEF};  //播放文件夹2
xdata uchar MP3Data40[7] = {0X7E,0X05,0X42,0X01,0X01,0X47,0XEF};  //播放文件夹1


void data_send_uart2(u8 *p2)
{
	uchar *temp2;
	temp2 = p2;
	for( ; p2<(temp2+(*(temp2+1))+2); p2++ )     // 发一帧数据
	{
		S2BUF = *p2;	//发一个字节 
		B_TX2_Busy = 1;
		while(B_TX2_Busy); 
	}
}

void receive()
{
	uchar i ;
	ES = 0 ;         //停止串口中断
	if(RX_finish && RX1_Buffer[0] == 0x5a && RX1_Buffer[1] == 0xa5)     //判断帧头
	{	
		RX_finish = 0;
		if(RX1_Buffer[2] != 0)         // 判断数据长度
		{
			for(i=2; i< RX1_Buffer[2] + 3; i++ )
			RX_DATA[i] = RX1_Buffer[i] ;
			receive_1frame_end = 1 ;
		}
	}
	ES = 1;         //启动串口中断
}



void com()
{	
	receive();
	if(receive_1frame_end == 1)
	{
		receive_1frame_end = 0 ;

		if(RX_DATA[3] == 0x83 && RX_DATA[4] == 0x00)
		{
			if(RX_DATA[5] == 0x0D)       //播放MP3
			{
				data_send_uart2(MP3Data1); //向MP3发送播放命令
			}
			else if(RX_DATA[5] == 0x0E)  //停止播放MP3
			{
				data_send_uart2(MP3Data4); //向MP3下发停止播放命令
			}
			else if(RX_DATA[5] == 0x11)  //曲目前进1首
			{
				data_send_uart2(MP3Data2);  //下一曲命令
			}
			else if(RX_DATA[5] == 0x12)  //曲目前进1首
			{
				data_send_uart2(MP3Data5);  //上一曲命令
			}
			else if(RX_DATA[5] == 0x0f)  //音量增加
			{
				data_send_uart2(MP3Data6);  
			}
			else if(RX_DATA[5] == 0x10)  //音量减小
			{
				data_send_uart2(MP3Data7);  
			}

		}
	}
}
			
void main(void)
{	
	 uart_int_init();
	while(1)
 {	 		
   com();
 }
}

