#pragma once
#include "Wire.h"
struct sensors_vec_t{float x,y,z;}; struct sensors_event_t{sensors_vec_t acceleration,gyro;float temperature;};
enum{MPU6050_RANGE_2_G,MPU6050_RANGE_4_G};enum{MPU6050_RANGE_250_DEG,MPU6050_RANGE_500_DEG};enum{MPU6050_BAND_260_HZ,MPU6050_BAND_21_HZ,MPU6050_BAND_44_HZ};
struct Adafruit_MPU6050{bool begin(int,TwoWire*,int=0){return true;}void setAccelerometerRange(int){}void setGyroRange(int){}void setFilterBandwidth(int){}bool getEvent(sensors_event_t*,sensors_event_t*,sensors_event_t*);};
