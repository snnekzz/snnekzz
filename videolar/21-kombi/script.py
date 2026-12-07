# Video 21: Kombi nasıl çalışır (konsept 1)
_S = [
 ("Kış sabahı. Musluğu sıcağa açtın. Duvardaki o beyaz kutunun içinde, tam o anda, bir zincirleme olay başlıyor.", "hook"),
 ("Su akmaya başlayınca, kombinin içindeki akış sensörü bunu hissediyor ve elektronik karta haber veriyor: sıcak su istendi.", "sensor"),
 ("Kart fanı çalıştırıyor, gaz valfini açıyor ve bir kıvılcımla alev yanıyor. Bir de güvenlik var: alev sensörü alevi göremezse, kart gazı hemen kesiyor.", "fire"),
 ("Alev, ana eşanjörün içindeki suyu ısıtıyor. Ama bu su peteklerin suyu. Senin musluğuna hiç gitmiyor.", "primary"),
 ("Burada üç yollu vana devreye giriyor. Peteklere giden yolu kapatıyor ve sıcak suyu plakalı eşanjöre yolluyor.", "valve"),
 ("Plakalı eşanjörde iki su yan yana akıyor ama hiç karışmıyor. Isı ince metal plakalardan geçiyor ve senin musluğuna giden şebeke suyu ısınıyor. Yani duşta, peteklerin suyuyla sadece el sıkışıyorsun.", "plate"),
 ("Yeni kombilerde bir hile daha var. Gaz yanınca su buharı çıkar. Yoğuşmalı kombi bu buharı yeniden suya çeviriyor ve içindeki ısıyı geri kazanıyor. Bu yüzden bacasından çıkan gaz çok daha soğuk.", "cond"),
 ("Bacada da iç içe iki boru var: biri atık gazı dışarı atıyor, diğeri temiz havayı içeri alıyor.", "flue"),
 ("Ve bütün bunlar, sen sadece musluğu açtığın için oluyor. Bir dahaki duşta, duvardaki kutuya bir teşekkür et.", "end"),
]
SEGMENTS = [(c, c, s, 0) for c, s in _S]
