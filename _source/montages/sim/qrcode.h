#pragma once
#include <cstdint>
extern "C"{
#include "qrgen.h"
}
typedef const uint8_t*esp_qrcode_handle_t;
struct esp_qrcode_config_t{void(*display_func)(esp_qrcode_handle_t);int max_qrcode_version;int qrcode_ecc_level;};
enum{ESP_QRCODE_ECC_LOW,ESP_QRCODE_ECC_MED,ESP_QRCODE_ECC_QUART,ESP_QRCODE_ECC_HIGH};
#define ESP_QRCODE_CONFIG_DEFAULT() esp_qrcode_config_t{nullptr,10,0}
inline int esp_qrcode_generate(esp_qrcode_config_t*c,const char*t){static uint8_t q[4000],tmp[4000];if(!qrcodegen_encodeText(t,tmp,q,(qrcodegen_Ecc)c->qrcode_ecc_level,1,c->max_qrcode_version,qrcodegen_Mask_AUTO,true))return -1;c->display_func(q);return 0;}
inline int esp_qrcode_get_size(esp_qrcode_handle_t q){return qrcodegen_getSize(q);}
inline bool esp_qrcode_get_module(esp_qrcode_handle_t q,int x,int y){return qrcodegen_getModule(q,x,y);}
