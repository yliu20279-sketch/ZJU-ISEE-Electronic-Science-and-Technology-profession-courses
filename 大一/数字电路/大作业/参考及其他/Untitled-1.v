now_time_hour = cur_hour[4]*16 + cur_hour[3]*8 + cur_hour[2]*4 + cur_hour[1]*2 + cur_hour[0]
now_time[15:12] = 4'd(now_time_hour / 10);
now_time[11:8]  = 4'd(now_time_hour % 10);
now_time_minute = cur_min[5]*32 + cur_min[4]*16 + cur_min[3]*8 + cur_min[2]*4 + cur_min[1]*2 + cur_min[0]
