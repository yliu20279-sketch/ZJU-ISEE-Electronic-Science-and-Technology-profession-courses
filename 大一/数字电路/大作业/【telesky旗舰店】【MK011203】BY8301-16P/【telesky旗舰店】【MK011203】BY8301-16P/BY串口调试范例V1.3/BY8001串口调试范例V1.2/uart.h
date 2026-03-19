

#ifndef _UART_H
#define _UART_H

#include "STC15Fxxxx.h"
#define FOSC  22118400

#define INIT_TIME	4000
#define BAUD1 115200 
//#define BAUD1 19200	     
#define BAUD2 2400       

#define MODE1T                      //Timer clock mode, comment this line is 12T mode, uncomment is 1T mode

#ifdef MODE1T
//#define T1MS (65536-FOSC/1000)      //1ms timer calculation method in 1T mode
#define T1MS (65536-FOSC/INIT_TIME)      //1ms timer calculation method in 1T mode
#else
#define T1MS (65536-FOSC/12/1000)   //1ms timer calculation method in 12T mode
#endif

void uart_int_init();	 


#endif	//_UART_H

