# -*- coding: utf-8 -*-
"""Ngân hàng nội dung cho web Trạng Nguyên Tiếng Việt lớp 2.
Toàn bộ câu văn, đoạn văn, bài thơ (trừ ca dao / đồng dao / thành ngữ / tục ngữ dân gian) là nội dung tự soạn."""

# ---------------------------------------------------------------- tên riêng
NAMES = """An Anh Ánh Ân Bảo Bình Châu Chi Cường Dũng Duyên Dương Đạt Đức Giang Hà Hải Hân Hiếu Hoa Hùng Hưng Huy
Khang Khánh Khoa Lan Linh Long Lâm Mai Minh My Nam Nga Ngọc Nhi Phong Phúc Quân Quang Sơn Tâm Thảo Thắng Trí Trang
Tuấn Tùng Uyên Vân Việt Vũ Vy Xuân Yến Lộc Loan Hương Hằng Hạnh Thư Thu Toàn Tiến Kiên Khôi Diệp Đông Bắc Ngân Nguyên""".split()

# ---------------------------------------------------------------- chữ cái -> từ
LETTER_WORDS = {
    "nghề nghiệp": "bác sĩ|ca sĩ|nông dân|thợ may|thợ xây|thợ mộc|thợ lặn|công an|kĩ sư|y tá|đầu bếp|họa sĩ|phi công|nhà văn|thợ điện|bộ đội|giáo viên",
    "tính cách": "hiền từ|vui vẻ|hiền lành|nhút nhát|tốt bụng|dịu dàng|thật thà|hài hước|vui tính|cởi mở",
    "phẩm chất": "can đảm|dũng cảm|trung thực|gan dạ|kiên trì|chăm chỉ|ngoan ngoãn|siêng năng|khiêm tốn|cần cù",
    "tình cảm": "yêu thương|đùm bọc|che chở|kính yêu|quý mến|thương yêu|nhớ nhung|gắn bó|chia sẻ",
    "môn thể thao": "đấu vật|bơi lội|cờ vua|bóng đá|cầu lông|võ thuật|nhảy dây|đá cầu|bóng rổ|kéo co|bóng chuyền",
    "con vật": "ngựa vằn|sư tử|cá heo|gà trống|chim sẻ|hươu sao|chim én|cá voi|ốc sên|chim công",
    "đồ dùng học tập": "bút chì|thước kẻ|cục tẩy|cặp sách|bảng con|quyển vở|hộp bút|phấn trắng",
    "loài hoa": "hoa hồng|hoa cúc|hoa lan|hoa sen|hoa đào|hoa mai|hoa huệ|hoa súng|hoa phượng",
}

# ---------------------------------------------------------------- câu để sắp xếp tiếng
SENTENCES = """Hồ Tây là một cảnh đẹp ở Hà Nội.
Chúng em đi tham quan Bảo tàng Hà Nội.
Bánh bèo là đặc sản nổi tiếng của xứ Huế.
Mẹ em là cô giáo dạy ở trường làng.
Bố em đang tưới cây ngoài vườn.
Đàn cò trắng bay lượn trên cánh đồng.
Mùa thu, lá vàng rơi đầy sân trường.
Em thích đọc truyện cổ tích vào buổi tối.
Chú mèo mướp nằm sưởi nắng bên hiên nhà.
Cả lớp chăm chú nghe cô giáo giảng bài.
Ông nội em trồng một cây bưởi trước sân.
Vịnh Hạ Long là một kì quan thiên nhiên.
Những bông hoa phượng nở đỏ rực sân trường.
Bà ngoại kể chuyện cổ tích cho em nghe.
Chúng em xếp hàng ngay ngắn trước giờ vào lớp.
Dòng sông quê em hiền hòa và trong xanh.
Chị gái em đang chăm chỉ học bài.
Cây bàng đầu ngõ đã nảy những lộc non.
Sáng nào em cũng dậy sớm tập thể dục.
Bạn Lan là lớp trưởng của lớp em.
Ngày Tết, cả nhà quây quần gói bánh chưng.
Đàn gà con chạy theo mẹ tìm mồi.
Phố cổ Hội An đẹp lung linh về đêm.
Em giúp mẹ quét nhà và nhặt rau.
Những đám mây trắng trôi lững lờ trên bầu trời.
Thư viện là nơi em thích đến nhất.
Chú bộ đội đứng gác nơi biên giới.
Cánh đồng lúa chín vàng óng như tấm thảm.
Bác nông dân đang cày ruộng trên đồng.
Chiếc cặp sách là người bạn thân của em.
Mặt trời đỏ rực nhô lên sau rặng tre.
Em và các bạn chơi nhảy dây trong giờ ra chơi.
Chùa Một Cột là di tích lịch sử ở Hà Nội.
Chú chim sơn ca hót líu lo trên cành.
Mẹ mua cho em một chiếc áo len mới.
Thành phố Đà Lạt có rất nhiều loài hoa đẹp.
Cô giáo khen em viết chữ đẹp.
Ông em thường đọc báo vào mỗi buổi sáng.
Chú gà trống gáy vang gọi mọi người thức dậy.
Em yêu quý ngôi trường thân thương của mình.
Dưới ao, đàn vịt bơi lội tung tăng.
Bạn Minh luôn giúp đỡ các bạn trong lớp.
Lăng Bác nằm giữa quảng trường Ba Đình.
Những hạt mưa rơi lộp độp trên mái tôn.
Em tặng mẹ một bông hoa hồng thật đẹp.
Gió thổi làm những cánh diều bay cao.
Quê nội em có một dòng sông xanh mát.
Bạn Hoa đang tưới nước cho bồn hoa.
Chú voi con có cái vòi rất dài.
Chợ nổi Cái Răng họp ngay trên sông.
Mùa xuân, cây cối đâm chồi nảy lộc.
Bố dạy em cách gấp thuyền giấy.
Bé Na ngoan ngoãn chào ông bà khi đi học.
Sân trường em có hai cây bàng to.
Đêm trung thu, chúng em rước đèn ông sao.""".split("\n")

# ---------------------------------------------------------------- thành ngữ (4 tiếng) : câu|nghĩa ; *từ* = chỗ trống khi điền
IDIOMS = """Mình đồng *da* sắt|thân thể rắn chắc, khỏe mạnh
Sức dài *vai* rộng|người khỏe mạnh, có sức lao động
Kề *vai* sát cánh|cùng bên nhau, chung sức làm một việc vì mục đích chung
Chân cứng *đá* mềm|có ý chí vượt qua mọi khó khăn, gian khổ
Một nắng hai *sương*|làm lụng vất vả ngoài đồng từ sáng sớm đến tối
Chịu thương chịu *khó*|chăm chỉ, cần cù, không ngại vất vả
Non xanh nước *biếc*|cảnh thiên nhiên tươi đẹp
Rừng vàng biển *bạc*|đất nước giàu tài nguyên, sản vật
Danh lam thắng *cảnh*|những cảnh đẹp nổi tiếng
Tre già măng *mọc*|lớp trước già đi thì có lớp sau thay thế
Nhà cao cửa *rộng*|nhà cửa khang trang, đầy đủ
Thức khuya dậy *sớm*|chăm chỉ, chịu khó làm việc
Học một biết *mười*|thông minh, học ít mà hiểu được nhiều
Uống nước nhớ *nguồn*|biết ơn những người đã làm nên thành quả cho mình
Lá lành đùm lá *rách*|người có điều kiện giúp đỡ người gặp khó khăn
Chân lấm tay *bùn*|làm việc vất vả nơi đồng ruộng
Dãi nắng dầm *mưa*|chịu đựng vất vả ngoài trời
Đồng cam cộng *khổ*|cùng nhau chia sẻ ngọt bùi, gian khổ
Mẹ tròn con *vuông*|mẹ và con đều khỏe mạnh, bình an
Trên kính dưới *nhường*|lễ phép với người trên, nhường nhịn người dưới
Đồng tâm hiệp *lực*|cùng một lòng, chung sức với nhau
Muôn người như *một*|mọi người đều đoàn kết, thống nhất
Ăn ngay nói *thẳng*|sống thật thà, ngay thẳng
Tay bắt mặt *mừng*|vui mừng, phấn khởi khi gặp nhau
Chung lưng đấu *cật*|cùng nhau góp sức làm việc
Mưa thuận gió *hòa*|thời tiết thuận lợi cho mùa màng
Cày sâu cuốc *bẫm*|chăm chỉ, cần cù làm ruộng
Thẳng cánh cò *bay*|cánh đồng rộng mênh mông
Đi guốc trong *bụng*|hiểu rõ suy nghĩ của người khác
Kính thầy yêu *bạn*|kính trọng thầy cô, yêu quý bạn bè
Ăn vóc học *hay*|ăn uống tốt thì khỏe, chăm học thì giỏi
Chăm học chăm *làm*|siêng năng học tập và làm việc
Hiền như *bụt*|rất hiền lành
Nhanh như *cắt*|rất nhanh nhẹn
Khỏe như *voi*|rất khỏe
Chậm như *rùa*|rất chậm chạp""".split("\n")

# ---------------------------------------------------------------- tục ngữ : câu|nghĩa
PROVERBS = """Ăn quả nhớ kẻ trồng *cây*.|biết ơn người đã làm ra thành quả cho mình hưởng
Có công mài sắt, có ngày nên *kim*.|kiên trì, nhẫn nại thì việc khó mấy cũng làm được
Tốt gỗ hơn tốt nước *sơn*.|phẩm chất bên trong quý hơn vẻ đẹp bề ngoài
Cái răng cái tóc là góc con *người*.|răng và tóc góp phần làm nên vẻ đẹp của con người
Một giọt máu đào hơn ao nước *lã*.|tình cảm ruột thịt quý hơn người dưng
Một nụ cười bằng mười thang thuốc *bổ*.|vui vẻ, lạc quan giúp con người khỏe mạnh
Học thầy không tày học *bạn*.|học hỏi từ bạn bè cũng rất quan trọng
Lửa thử vàng, gian nan thử *sức*.|khó khăn giúp thử thách ý chí, sức lực của con người
Chim có tổ, người có *tông*.|ai cũng có cội nguồn, tổ tiên
Gần mực thì đen, gần đèn thì *sáng*.|bạn bè, môi trường sống ảnh hưởng tới con người
Thương người như thể thương *thân*.|yêu thương người khác như yêu thương chính mình
Một con ngựa đau, cả tàu bỏ *cỏ*.|cùng chia sẻ, đồng cảm với nỗi đau của người trong tập thể
Không thầy đố mày làm *nên*.|thầy cô có vai trò rất quan trọng
Đi một ngày đàng, học một sàng *khôn*.|đi nhiều nơi giúp ta hiểu biết thêm nhiều điều
Kiến tha lâu cũng đầy *tổ*.|chăm chỉ góp nhặt dần sẽ có kết quả lớn
Nước chảy đá *mòn*.|kiên trì, bền bỉ thì sẽ làm được việc khó
Chị ngã em *nâng*.|anh chị em yêu thương, giúp đỡ lẫn nhau
Tiên học lễ, hậu học *văn*.|trước hết phải học lễ phép, đạo đức
Lời chào cao hơn mâm *cỗ*.|lời chào hỏi lễ phép rất đáng quý
Bán anh em xa, mua láng giềng *gần*.|hàng xóm gần gũi có thể giúp đỡ nhau lúc cần
Đói cho sạch, rách cho *thơm*.|dù nghèo khó vẫn giữ phẩm chất trong sạch
Cây ngay không sợ chết *đứng*.|người ngay thẳng thì không sợ bị nói oan
Ăn có nhai, nói có *nghĩ*.|cần suy nghĩ cẩn thận trước khi nói
Tay làm hàm nhai, tay quai miệng *trễ*.|có làm việc thì mới có cái ăn
Giấy rách phải giữ lấy *lề*.|dù khó khăn vẫn phải giữ nề nếp tốt
Một miếng khi đói bằng một gói khi *no*.|giúp đỡ lúc người khác khó khăn là rất quý
Ăn trông nồi, ngồi trông *hướng*.|cư xử lịch sự, đúng mực
Anh em như thể tay *chân*.|anh em gắn bó với nhau như tay với chân
Muốn biết phải hỏi, muốn giỏi phải *học*.|chăm hỏi, chăm học thì sẽ giỏi
Nhiều sao thì nắng, vắng sao thì *mưa*.|kinh nghiệm đoán thời tiết qua sao trên trời
Ở hiền thì gặp *lành*.|sống tốt sẽ gặp được điều tốt
Có chí thì *nên*.|có ý chí quyết tâm thì sẽ thành công
Một cây làm chẳng nên non, ba cây chụm lại nên hòn núi *cao*.|đoàn kết sẽ tạo nên sức mạnh lớn
Uốn cây từ thuở còn non, dạy con từ thuở con còn *bi bô*.|phải dạy trẻ từ khi còn nhỏ""".split("\n")

# ---------------------------------------------------------------- thơ, ca dao, đồng dao 4-5 dòng (CD=ca dao, DD=đồng dao, TH=thơ tự soạn)
VERSES = """CD|Công cha như núi Thái Sơn, / Nghĩa mẹ như nước trong nguồn chảy ra. / Một lòng thờ mẹ kính cha, / Cho tròn chữ hiếu mới là đạo con.
CD|Cày đồng đang buổi ban trưa, / Mồ hôi thánh thót như mưa ruộng cày. / Ai ơi bưng bát cơm đầy, / Dẻo thơm một hạt đắng cay muôn phần.
CD|Anh em nào phải người xa, / Cùng chung bác mẹ, một nhà cùng thân. / Yêu nhau như thể tay chân, / Anh em hòa thuận hai thân vui vầy.
CD|Rủ nhau xem cảnh Kiếm Hồ, / Xem cầu Thê Húc, xem chùa Ngọc Sơn. / Đài Nghiên, Tháp Bút chưa mòn, / Hỏi ai gây dựng nên non nước này?
CD|Gió đưa cành trúc la đà, / Tiếng chuông Trấn Vũ, canh gà Thọ Xương. / Mịt mù khói tỏa ngàn sương, / Nhịp chày Yên Thái, mặt gương Tây Hồ.
CD|Trong đầm gì đẹp bằng sen, / Lá xanh bông trắng lại chen nhị vàng. / Nhị vàng bông trắng lá xanh, / Gần bùn mà chẳng hôi tanh mùi bùn.
CD|Ngày nào em bé cỏn con, / Bây giờ em đã lớn khôn thế này. / Cơm cha, áo mẹ, chữ thầy, / Nghĩ sao cho bõ những ngày ước ao.
CD|Sâu nhất là sông Bạch Đằng, / Ba lần giặc đến ba lần giặc tan. / Cao nhất là núi Lam Sơn, / Có ông Lê Lợi trong ngàn bước ra.
CD|Làng tôi có lũy tre xanh, / Có sông Tô Lịch uốn quanh xóm làng. / Bên bờ vải, nhãn hai hàng, / Dưới sông cá lội từng đàn tung tăng.
CD|Trâu ơi ta bảo trâu này, / Trâu ra ngoài ruộng trâu cày với ta. / Cấy cày vốn nghiệp nông gia, / Ta đây trâu đấy ai mà quản công.
CD|Đố ai đếm được lá rừng, / Đố ai đếm được mấy tầng trời cao. / Đố ai đếm được vì sao, / Đố ai đếm được công lao mẹ thầy.
CD|Con cò mà đi ăn đêm, / Đậu phải cành mềm lộn cổ xuống ao. / Ông ơi ông vớt tôi nao, / Tôi có lòng nào ông hãy xáo măng.
DD|Bà còng đi chợ trời mưa, / Cái tôm cái tép đi đưa bà còng. / Đưa bà qua quãng đường cong, / Đưa bà vào tận ngõ trong nhà bà.
DD|Con mèo mà trèo cây cau, / Hỏi thăm chú chuột đi đâu vắng nhà. / Chú chuột đi chợ đường xa, / Mua mắm mua muối giỗ cha chú mèo.
DD|Cái bống là cái bống bang, / Khéo sảy khéo sàng cho mẹ nấu cơm. / Mẹ bống đi chợ đường trơn, / Bống ra gánh đỡ chạy cơn mưa ròng.
DD|Rồng rắn lên mây, / Có cây núc nác, / Hỏi thăm thầy thuốc, / Có nhà hay không?
DD|Nu na nu nống, / Cái cống nằm trong, / Cái ong nằm ngoài, / Củ khoai chấm mật.
DD|Dung dăng dung dẻ, / Dắt trẻ đi chơi, / Đến cửa nhà trời, / Lạy cậu lạy mợ.
DD|Kéo cưa lừa xẻ, / Ông thợ nào khỏe, / Về ăn cơm vua, / Ông thợ nào thua, / Về bú tí mẹ.
DD|Tập tầm vông, / Tay không tay có, / Tập tầm vó, / Tay có tay không.
DD|Ông giẳng ông giăng, / Xuống chơi với tôi, / Có bầu có bạn, / Có ván cơm xôi.
DD|Con công hay múa, / Nó múa làm sao? / Nó rụt cổ vào, / Nó xòe cánh ra.
TH|Sáng nay em đến trường, / Nắng vàng trải con đường. / Chim hót chào em bé, / Lá xanh vẫy yêu thương.
TH|Mẹ ơi con đã lớn, / Biết quét nhà nhặt rau. / Con tưới cây trước ngõ, / Hoa nở thắm một màu.
TH|Ông trăng tròn vành vạnh, / Treo lơ lửng trên cao. / Soi sáng đường em bé, / Rước đèn ông sao vào.
TH|Bàn tay em bé nhỏ, / Biết gấp chiếc thuyền con. / Thả trôi trên dòng nước, / Mang ước mơ xanh tròn.
TH|Mùa xuân về trên bản, / Hoa đào nở hồng tươi. / Em mặc áo đẹp mới, / Theo mẹ đi chơi vui.
TH|Con đường làng nho nhỏ, / Lũy tre xanh rì rào. / Chiều chiều em thả diều, / Diều bay lên thật cao.
TH|Cô giáo như mẹ hiền, / Dạy em từng nét chữ. / Em chăm ngoan học giỏi, / Cho cô vui mỗi ngày.
TH|Chú gà trống mào đỏ, / Gáy vang ò ó o. / Gọi mặt trời thức dậy, / Gọi em bé đến trường.
TH|Ngôi nhà em xinh xắn, / Có giàn mướp trước sân. / Bố trồng thêm cây ổi, / Mẹ trồng thêm luống rau.
TH|Em yêu dòng sông nhỏ, / Nước trong vắt hiền hòa. / Thuyền ai xuôi theo gió, / Câu hò vang xa xa.
TH|Lớp em có bốn tổ, / Tổ nào cũng chăm ngoan. / Giờ chơi cùng nhảy dây, / Giờ học cùng làm toán.
TH|Mùa hè hoa phượng đỏ, / Ve kêu khắp sân trường. / Bạn bè chia tay nhé, / Hẹn mùa thu tựu trường.
TH|Cánh đồng lúa chín vàng, / Gió đưa hương thơm ngát. / Bác nông dân gặt lúa, / Nụ cười vui rộn ràng.
TH|Mặt trời như quả bóng, / Đỏ rực phía chân trời. / Đàn chim bay về tổ, / Hoàng hôn buông xuống rồi.
TH|Chiếc lá bàng xanh biếc, / Che nắng cho sân trường. / Mùa đông lá đỏ thắm, / Rụng xuống như yêu thương.
TH|Bố em là bộ đội, / Canh giữ đảo xa xôi. / Em ở nhà ngoan ngoãn, / Chờ bố về thăm thôi.
TH|Con mèo nhà em đó, / Bộ lông mượt như nhung. / Đêm đêm rình bắt chuột, / Ngày nằm sưởi nắng hồng.
TH|Hoa sen trong đầm nước, / Thơm ngát cả làng quê. / Em hái về tặng mẹ, / Hương sen theo lối về.
TH|Hạt mưa rơi tí tách, / Gõ nhịp trên mái nhà. / Vườn rau xanh mơn mởn, / Cây cối hát ca ca.
TH|Bà em tóc bạc trắng, / Kể chuyện cổ tích hay. / Cháu ngồi nghe say mê, / Quên cả trời sắp tối.""".split("\n")

# ---------------------------------------------------------------- đoạn văn (4-5 câu, thứ tự đúng)
PARAGRAPHS = """Sáng chủ nhật, cả nhà em đi chợ hoa.|Chợ hoa đông vui và rực rỡ sắc màu.|Mẹ chọn mua một chậu cúc vàng.|Em thì thích nhất những bông hồng đỏ thắm.|Chúng em trở về nhà với niềm vui tràn ngập.
Hôm nay, lớp em trồng cây ở vườn trường.|Đầu tiên, cô giáo hướng dẫn chúng em đào hố.|Sau đó, chúng em đặt cây con vào hố và lấp đất.|Cuối cùng, cả lớp cùng nhau tưới nước cho cây.|Ai cũng mong cây mau lớn.
Nhà em có một chú chó tên là Mực.|Mực có bộ lông đen tuyền, óng mượt.|Mỗi khi em đi học về, Mực lại chạy ra mừng rỡ.|Em rất yêu quý chú chó nhỏ của mình.
Mỗi sáng, em thức dậy lúc sáu giờ.|Em gấp chăn màn rồi đi đánh răng, rửa mặt.|Sau đó, em ăn sáng cùng cả nhà.|Đúng bảy giờ, bố đưa em đến trường.
Cuối tuần, bố mẹ đưa em về quê thăm ông bà.|Vừa đến ngõ, em đã thấy bà đứng đợi.|Bà ôm em vào lòng và hỏi han đủ điều.|Buổi chiều, ông dẫn em ra đồng thả diều.|Em mong được về quê thật nhiều lần nữa.
Trường em nằm bên cạnh một cánh đồng lúa.|Sân trường rộng rãi, có nhiều cây xanh.|Các phòng học sạch sẽ và thoáng mát.|Em rất yêu ngôi trường của mình.
Tối qua, trời đổ mưa rất to.|Sấm chớp ầm ầm làm em sợ hãi.|Mẹ ngồi bên cạnh, ôm em vào lòng.|Nghe mẹ kể chuyện, em ngủ thiếp đi lúc nào không biết.
Em giúp mẹ làm bánh cho bữa sáng.|Đầu tiên, mẹ trộn bột với trứng và sữa.|Tiếp theo, em khuấy đều cho bột thật mịn.|Sau đó, mẹ đổ bột vào chảo và rán vàng.|Những chiếc bánh thơm phức làm cả nhà thích thú.
Mùa xuân đã về trên quê hương em.|Cây cối đâm chồi nảy lộc xanh non.|Chim én bay lượn từng đàn trên bầu trời.|Mọi người vui vẻ chuẩn bị đón Tết.
Trong giờ ra chơi, sân trường thật nhộn nhịp.|Các bạn nam chơi đá cầu ở góc sân.|Các bạn nữ chơi nhảy dây dưới gốc bàng.|Tiếng trống vang lên, mọi người xếp hàng vào lớp.
Bố em là một bác sĩ.|Hằng ngày, bố đến bệnh viện từ rất sớm.|Bố khám bệnh và chăm sóc cho nhiều người.|Em mong lớn lên sẽ giỏi giang như bố.
Chiều nay, em và mẹ đi siêu thị.|Mẹ đưa cho em tờ giấy ghi những thứ cần mua.|Em đẩy xe, còn mẹ chọn rau và hoa quả.|Về đến nhà, em giúp mẹ xếp đồ vào tủ lạnh.
Hôm qua, em được điểm mười môn Tiếng Việt.|Vừa về đến nhà, em khoe ngay với mẹ.|Mẹ xoa đầu em và khen em chăm ngoan.|Em tự hứa sẽ cố gắng học tốt hơn nữa.
Bà em đã ngoài bảy mươi tuổi.|Tóc bà đã bạc trắng như cước.|Tuy vậy, bà vẫn rất nhanh nhẹn và khỏe mạnh.|Mỗi tối, bà thường kể chuyện cổ tích cho em nghe.
Năm nay, em được đi xem pháo hoa đêm giao thừa.|Đúng mười hai giờ, những chùm pháo hoa bừng sáng trên bầu trời.|Pháo hoa có đủ màu xanh, đỏ, tím, vàng.|Mọi người reo hò chào đón năm mới.
Bạn Nam có một chiếc xe đạp mới.|Lúc đầu, Nam chưa biết đi nên bị ngã mấy lần.|Bố kiên nhẫn giữ xe và hướng dẫn Nam.|Sau một tuần tập luyện, Nam đã đạp xe thành thạo.
Mùa hè, em được về quê ngoại chơi.|Quê ngoại có cánh đồng rộng và dòng sông trong mát.|Buổi sáng, em theo ông ra vườn hái quả.|Buổi chiều, em cùng các bạn tắm sông và thả diều.
Hôm nay là sinh nhật mẹ.|Em và bố bí mật chuẩn bị một chiếc bánh kem.|Em còn tự tay vẽ một tấm thiệp tặng mẹ.|Khi nhận quà, mẹ cảm động ôm em thật chặt.
Sau cơn mưa, bầu trời trong xanh trở lại.|Một chiếc cầu vồng hiện ra rực rỡ.|Những giọt nước còn đọng lấp lánh trên lá cây.|Lũ chim lại ríu rít gọi nhau đi kiếm mồi.
Lớp em tổ chức quyên góp sách vở cho các bạn vùng cao.|Bạn nào cũng mang đến những cuốn sách còn mới.|Cô giáo cùng chúng em gói sách thật cẩn thận.|Chúng em mong các bạn sẽ có thêm nhiều sách hay để đọc.""".split("\n")

STORIES = """Thỏ và Rùa thi chạy.|Thỏ cậy mình chạy nhanh nên nằm ngủ giữa đường.|Rùa thì cứ chậm rãi bò về phía trước, không nghỉ chút nào.|Khi Thỏ tỉnh dậy, Rùa đã gần tới đích.|Thỏ cố chạy thật nhanh nhưng vẫn thua Rùa.
Một chú Kiến khát nước, bò xuống suối uống nước.|Chẳng may, một làn sóng ập đến cuốn Kiến đi.|Chim Gáy đậu trên cành cây thấy vậy liền thả xuống một cành khô.|Kiến bám vào cành khô và lên được bờ an toàn.|Kiến rất biết ơn Chim Gáy.
Bé Mai được mẹ cho một quả táo to.|Mai định ăn ngay nhưng chợt nhớ đến em trai.|Mai cắt quả táo làm đôi, đưa phần to hơn cho em.|Em trai vui vẻ cảm ơn chị.|Mẹ nhìn thấy, mỉm cười khen Mai biết nhường em.
Trên đường đi học, Tuấn nhặt được một chiếc ví.|Trong ví có tiền và giấy tờ của một bác.|Tuấn mang chiếc ví đến nộp cho chú công an.|Chú công an đã tìm được người đánh rơi và trả lại ví.|Bác ấy cảm ơn Tuấn và khen cậu là cậu bé thật thà.
Có một cậu bé rất lười học.|Một hôm, cậu thấy bà cụ ngồi mài thỏi sắt bên đường.|Bà cụ nói sẽ mài thỏi sắt thành một chiếc kim khâu.|Cậu bé hiểu ra rằng kiên trì thì việc gì cũng làm được.|Từ đó, cậu chăm chỉ học hành.
Một con quạ khát nước tìm thấy một cái lọ.|Nước trong lọ quá ít, quạ không thể uống được.|Quạ nghĩ ra cách gắp từng viên sỏi bỏ vào lọ.|Nước trong lọ dâng lên dần dần.|Cuối cùng, quạ đã uống được nước.
Gà con mải chơi nên đi lạc mẹ.|Trời tối dần, Gà con sợ hãi kêu chiếp chiếp.|Bác Đom Đóm bay tới, thắp đèn soi đường cho Gà con.|Nhờ bác Đom Đóm, Gà con đã tìm được về nhà.|Gà mẹ ôm con vào lòng và cảm ơn bác Đom Đóm.
Sóc con hái được rất nhiều hạt dẻ.|Sóc không ăn một mình mà mang chia cho các bạn.|Mùa đông đến, Sóc bị ốm không đi kiếm ăn được.|Các bạn liền mang thức ăn đến thăm Sóc.|Sóc cảm động vì có những người bạn tốt.
Hôm ấy, lớp em có bài kiểm tra Toán.|Bạn Hà quên mang bút chì.|Em liền cho Hà mượn chiếc bút chì của mình.|Hà cảm ơn em và làm bài thật tốt.|Từ đó, chúng em trở thành đôi bạn thân.
Ve Sầu mải ca hát suốt cả mùa hè.|Trong khi đó, Kiến chăm chỉ tha mồi về tổ.|Mùa đông đến, Ve Sầu không có gì để ăn.|Ve Sầu đến nhà Kiến xin chút thức ăn.|Từ đó, Ve Sầu hiểu rằng phải biết chăm chỉ và lo xa.""".split("\n")

# ---------------------------------------------------------------- chính tả: cặp đúng|sai
PAIRS = """nắng nóng|lắng nóng
lo lắng|no lắng
nông dân|lông dân
lấp lánh|nấp lánh
lung linh|nung linh
nồi niêu|lồi niêu
lá cây|ná cây
nước non|lước non
lũ lụt|nũ lụt
nết na|lết na
lưỡi liềm|nưỡi liềm
náo nhiệt|láo nhiệt
lặng lẽ|nặng lẽ
nòng nọc|lòng nọc
long lanh|nong lanh
năm học|lăm học
no nê|lo nê
lười biếng|nười biếng
nặng nề|lặng nề
leo núi|neo núi
lạnh lẽo|nạnh lẽo
nảy mầm|lảy mầm
nũng nịu|lũng nịu
ngọn lửa|ngọn nửa
cái nón|cái lón
bông lúa|bông núa
nâng niu|lâng niu
lam lũ|nam lũ
nao núng|lao núng
sạch sẽ|xạch sẽ
xinh xắn|sinh xắn
sáng sủa|xáng sủa
xanh xao|sanh xao
sung sướng|xung sướng
quả xoài|quả soài
con sẻ|con xẻ
xôn xao|sôn xao
sương sớm|xương sớm
sản xuất|sản suất
xứ sở|sứ sở
sắc sảo|xắc sảo
xe đạp|se đạp
sông suối|xông suối
xuất sắc|suất sắc
sân trường|xân trường
củ sắn|củ xắn
xa xôi|sa xôi
sáng suốt|xáng suốt
xấu xí|sấu xí
sinh nhật|xinh nhật
cái xẻng|cái sẻng
con sâu|con xâu
xâu kim|sâu kim
rạp xiếc|rạp xiết
trung thực|chung thực
chăm chỉ|trăm chỉ
trong trẻo|chong trẻo
che chở|tre chở
trái cây|chái cây
chim chóc|trim chóc
trò chơi|chò chơi
chân trời|trân trời
trường học|chường học
chú ý|trú ý
con trâu|con châu
chợ Tết|trợ Tết
chăn trâu|trăn trâu
trật tự|chật tự
cây tre|cây che
chong chóng|trong chóng
trăng tròn|chăng tròn
quả chuối|quả truối
trẻ em|chẻ em
chăm sóc|trăm sóc
trang trí|chang trí
chói chang|trói chang
chạy nhảy|trạy nhảy
trống trường|chống trường
truyền thống|chuyền thống
rau muống|dau muống
giản dị|dản dị
dịu dàng|rịu dàng
rực rỡ|dực rỡ
gia đình|da đình
da dẻ|gia dẻ
rộn ràng|dộn ràng
giúp đỡ|dúp đỡ
dạy dỗ|rạy dỗ
reo hò|deo hò
giọt mưa|dọt mưa
dòng sông|ròng sông
rổ rá|dổ rá
con dế|con giế
gió mát|dó mát
rung rinh|dung rinh
dũng cảm|rũng cảm
giấy trắng|dấy trắng
giỏ hoa|dỏ hoa
gia vị|da vị
rạng rỡ|dạng rỡ
giặt giũ|dặt giũ
cá rô|cá dô
ra rả|da rả
nghiêm trang|nghiêm tran
chan hòa|chang hòa
hoa lan|hoa lang
lan can|lang can
ngỡ ngàng|ngỡ ngàn
bàn tay|bàng tay
khang trang|khan trang
thênh thang|thênh than
giàn mướp|giàng mướp
vội vàng|vội vàn
cái thang|cái than
bạn bè|bạng bè
tan học|tang học
sợi len|sợi leng
khen ngợi|kheng ngợi
leng keng|len ken
then cửa|theng cửa
hoa sen|hoa seng
chen chúc|cheng chúc
tiếng kẻng|tiếng kẻn
xà beng|xà ben
dế mèn|dế mèng
đèn điện|đèng điện
bữa tiệc|bữa tiệt
công việc|công việt
tha thiết|tha thiếc
cạn kiệt|cạn kiệc
tiếc nuối|tiết nuối
mải miết|mải miếc
thiệt thòi|thiệc thòi
miệt mài|miệc mài
nhiệt tình|nhiệc tình
hiểu biết|hiểu biếc
chiếc lá|chiết lá
viết bài|viếc bài
buồn bã|buồng bã
chuông reo|chuôn reo
luống rau|luốn rau
rau muống|rau muốn
chuồn chuồn|chuồng chuồn
cuồn cuộn|cuồng cuộn
cấp cứu|cấp cíu
con cừu|con cìu
quả lựu|quả lịu
cái rìu|cái rừu
ưu điểm|iu điểm
trìu mến|trừu mến
chịu khó|chựu khó
sẵn sàng|sẳn sàng
tỉ mỉ|tỉ mĩ
ngẫm nghĩ|ngẩm nghĩ
hồ hởi|hồ hỡi
lẫy lừng|lẩy lừng
kĩ lưỡng|kỉ lưỡng
đủng đỉnh|đũng đỉnh
thong thả|thong thã
suy nghĩ|suy nghỉ
mãi mãi|mải mãi
sửa chữa|sữa chữa
giữ gìn|giử gìn
rõ ràng|rỏ ràng
vẽ tranh|vẻ tranh
mỏi mệt|mõi mệt
kể chuyện|kễ chuyện
cũ kĩ|củ kĩ
nhỏ bé|nhõ bé
lẽ phải|lẻ phải
kéo co|céo co
ghế gỗ|gế gỗ
nghe nhạc|nge nhạc
ngõ nhỏ|nghõ nhỏ
ghi nhớ|gi nhớ
gồ ghề|ghồ ghề
con kiến|con ciến
cây cầu|cây kầu
kẹo dẻo|cẹo dẻo
nghỉ hè|ngỉ hè
cái kéo|cái céo
keo dán|ceo dán
nghề nghiệp|ngề nghiệp
cái kìm|cái cìm""".split("\n")

# bộ ba ghép tiếng đúng chính tả (không ghép chéo được)
CT_TRIPLES = """rộn|ràng;giản|dị;dịu|dàng
rực|rỡ;gia|đình;dạy|dỗ
sạch|sẽ;xanh|xao;sung|sướng
chăm|chỉ;trung|thực;che|chở
lấp|lánh;nắng|nóng;lo|lắng
trong|trẻo;chói|chang;trật|tự
lung|linh;nết|na;lặng|lẽ
xôn|xao;sáng|sủa;xinh|xắn
sẵn|sàng;tỉ|mỉ;ngẫm|nghĩ
nao|núng;lam|lũ;nặng|nề
reo|hò;giọt|mưa;da|dẻ
khang|trang;ngỡ|ngàng;lan|can
miệt|mài;tha|thiết;bữa|tiệc
khen|ngợi;chen|chúc;xà|beng
trìu|mến;cấp|cứu;nâng|niu
gồ|ghề;nghỉ|ngơi;kéo|co""".split("\n")

# câu có từ cần chú ý chính tả: [đúng|sai]
CT_SENT = """Những chú cừu đang thung thăng gặm cỏ trong [trang|chang] trại dưới cái nắng chói [chang|trang].
Xuân về, những bông hoa [xinh|sinh] xắn khoe sắc khiến khu vườn [sinh|xinh] động hẳn lên.
Em bé mới [sinh|xinh] nhà cô Trang rất [xinh|sinh] xắn và đáng yêu.
Bông cùng mẹ đi chợ mua [rau|dau] cải.
Mọi người cùng nhau dọn dẹp, [trang|chang] trí nhà cửa đón Tết.
Uống nước nhớ nguồn là [truyền|chuyền] thống tốt đẹp của dân tộc ta.
Ánh [nắng|lắng] ban mai chiếu xuống những bông cỏ [lau|nau] trên cánh đồng.
Bố chở bé đi học trên con đường đất [nằm|lằm] giữa cánh đồng.
Mặt trời [chiếu|triếu] những tia nắng vàng xuống con kênh đầu làng.
Hai đứa trẻ cưỡi trâu, rủ nhau ca hát [vang|van] cả cánh đồng.
Lũ trẻ [nô|lô] đùa vui vẻ trên bãi cỏ.
Mẹ [nấu|lấu] cơm, còn bố [lau|nau] nhà.
Dòng sông [lấp|nấp] lánh dưới ánh trăng.
Bạn Lan rất [chăm|trăm] chỉ học bài.
Ông em trồng một hàng [tre|che] xanh trước ngõ.
Bầu trời [trong|chong] xanh không một gợn mây.
Em [xếp|sếp] sách vở gọn gàng vào cặp.
Chú [sóc|xóc] nhảy nhót trên cành cây.
Những giọt [sương|xương] long lanh đọng trên lá.
Mẹ mua cho em một chiếc [xe|se] đạp mới.
Sân trường [sạch|xạch] sẽ và thoáng mát.
Đàn [chim|trim] bay về tổ khi trời [chiều|triều] tối.
Em [giúp|dúp] bà xâu kim.
Cơn [gió|dó] mát thổi vào phòng học.
Bé [reo|deo] lên khi thấy cầu vồng.
Những bông hoa [rực|dực] rỡ trong nắng sớm.
Giọng nói của mẹ em rất [dịu|rịu] dàng.
Cô giáo [dạy|rạy] chúng em hát.
Bạn Nam luôn [sẵn|sẳn] sàng giúp đỡ mọi người.
Em tô màu bức tranh rất [tỉ|tĩ] mỉ.
Bố đang [sửa|sữa] chiếc quạt điện.
Cả lớp cùng nhau [giữ|giử] gìn vệ sinh chung.
Em uống một cốc [sữa|sửa] trước khi đi học.
Bà [kể|kễ] cho em nghe chuyện cổ tích.
Chú bộ đội rất [dũng|dủng] cảm.
Gà mẹ dẫn đàn con đi [kiếm|ciếm] mồi.
Em ngồi [nghe|nge] cô giáo giảng bài.
Chiếc [ghế|gế] gỗ đặt cạnh bàn học.
Tiếng [kẻng|kẻn] báo giờ tan học vang lên.
Mẹ đan cho em chiếc khăn [len|leng] đỏ.
Đầm [sen|seng] nở hoa thơm ngát.
Cô giáo [khen|kheng] em viết chữ đẹp.
Ông dùng cái [xẻng|xẻn] để xúc đất.
Em rất thích xem [xiếc|xiết] thú.
Chị Mai [miệt|miệc] mài luyện chữ mỗi tối.
Em [tiếc|tiết] vì không được đi tham quan cùng lớp.
Bé uống [nước|lước] rồi đi ngủ.
Quả [lựu|lịu] chín đỏ trên cành.
Chú [cừu|cìu] có bộ lông trắng như bông.
Mẹ âu yếm [nâng|lâng] niu em bé.
Bé Hà khóc vì [buồn|buồng] ngủ.
Tiếng [chuông|chuôn] báo hiệu giờ vào lớp.
Em giúp ông tưới [luống|luốn] rau cải.
Cầu thang nhà em có [lan|lang] can bằng gỗ.
Cô hiệu trưởng đứng nghiêm [trang|tran] chào cờ.
Cái [thang|than] dựa vào tường để bố trèo lên mái nhà.
Em ôn bài rất [kĩ|kỉ] lưỡng trước khi đi ngủ.
Ông em [ngẫm|ngẩm] nghĩ một lúc rồi mỉm cười.
Cả nhà ăn [bữa|bửa] cơm tối thật vui vẻ.
Chú [chuồn|chuồng] chuồn đậu trên ngọn cỏ.
Trên trời, ông [trăng|chăng] tròn vành vạnh.
Bé [nắm|lắm] tay mẹ đi dạo phố.
Những chiếc lá [vàng|vàn] rơi xào xạc.
Bố dắt xe đạp ra khỏi [cổng|cổn].
Bạn Huy rất [nhiệt|nhiệc] tình giúp đỡ bạn bè.
Các bạn [chen|cheng] chúc nhau xem bảng tin.
Mùa hè, em được nghỉ [hè|hẹ] ở quê ngoại.""".split("\n")

# vật / con vật có hình (emoji) : emoji|tên|tiếng chứa âm cần xét
EMOJI = """📚|quyển sách|sách
🐿️|con sóc|sóc
🦁|sư tử|sư
🥛|cốc sữa|sữa
⭐|ngôi sao|sao
🐌|ốc sên|sên
🚲|xe đạp|xe
🥭|quả xoài|xoài
🪣|cái xô|xô
🌭|xúc xích|xúc
🦴|khúc xương|xương
🚌|xe buýt|xe
🧼|xà phòng|xà
🍃|chiếc lá|lá
🍐|quả lê|lê
🔥|ngọn lửa|lửa
🐷|con lợn|lợn
📢|cái loa|loa
⛺|cái lều|lều
🐫|lạc đà|lạc
🍄|cây nấm|nấm
🍇|chùm nho|nho
🕯️|cây nến|nến
🎀|cái nơ|nơ
💧|giọt nước|nước
🍌|quả chuối|chuối
🍋|quả chanh|chanh
🐶|con chó|chó
🐦|con chim|chim
🐭|con chuột|chuột
🔑|chìa khóa|chìa
🧹|cái chổi|chổi
🔔|cái chuông|chuông
🥁|cái trống|trống
🐃|con trâu|trâu
🥚|quả trứng|trứng
🌙|ông trăng|trăng
🎋|cây tre|tre
🍵|chén trà|trà
🖼️|bức tranh|tranh
🍉|quả dưa hấu|dưa
🥥|quả dừa|dừa
🩴|đôi dép|dép
🐐|con dê|dê
🍓|quả dâu tây|dâu
👟|đôi giày|giày
🛏️|cái giường|giường
📄|tờ giấy|giấy
🐢|con rùa|rùa
🐍|con rắn|rắn
🐉|con rồng|rồng
🥬|bó rau|rau
🤖|rô bốt|rô""".split("\n")
EMOJI_FRUIT = {"🥭", "🍐", "🍇", "🍌", "🍋", "🍉", "🥥", "🍓"}
EMOJI_ANIMAL = {"🐿️", "🦁", "🐌", "🐷", "🐫", "🐶", "🐦", "🐭", "🐃", "🐐", "🐢", "🐍", "🐉"}

# tên tỉnh, thành phố
PLACES = """Hà Nội|Hải Phòng|Đà Nẵng|Cần Thơ|Quảng Ninh|An Giang|Thanh Hóa|Nghệ An|Lạng Sơn|Cao Bằng|Bắc Ninh|Ninh Bình|Đồng Nai|Bình Dương|Lào Cai|Hà Giang|Sơn La|Điện Biên|Quảng Bình|Quảng Trị|Khánh Hòa|Lâm Đồng|Kiên Giang|Cà Mau|Bến Tre|Vĩnh Long|Tây Ninh|Thái Nguyên|Phú Thọ|Hưng Yên|Nam Định|Thái Bình|Hòa Bình|Yên Bái|Gia Lai|Bình Định|Phú Yên|Quảng Nam|Long An|Đồng Tháp""".split("|")
PEOPLE = """Nguyễn Hoàng Thanh Bình|Trần Minh Khang|Lê Thị Thu Hà|Phạm Gia Bảo|Võ Ngọc Anh|Đỗ Quang Huy|Bùi Thảo Vy|Hoàng Đức Minh|Ngô Bảo Châu|Đặng Thùy Linh|Vũ Tiến Đạt|Phan Mỹ Duyên|Trịnh Hải Nam|Lý Thanh Tâm|Mai Phương Thảo|Đinh Công Tuấn|Hồ Ngọc Hân|Dương Khánh An|Lương Thế Vinh|Tạ Quỳnh Như""".split("|")
NAME_TEMPLATES = """Bạn {Mai Anh} và bạn {Quốc Huy} cùng quê ở {Thanh Hóa}.
Chú {Dũng} là bố của bạn {Mai Anh}, chú đang công tác ở tỉnh {An Giang}.
Hè này, gia đình bạn {Minh Khang} đi du lịch {Đà Nẵng} và phố cổ {Hội An}.
Cô {Lan} dạy chúng em ở trường Tiểu học {Kim Đồng}.
Ông bà ngoại của bạn {Thảo Vy} sống ở thành phố {Cần Thơ}.
Bạn {Gia Bảo} được bố mẹ cho đi thăm vịnh {Hạ Long} ở tỉnh {Quảng Ninh}.
Anh {Tuấn} học đại học ở {Hà Nội}, còn chị {Ngọc Hân} học ở {Huế}.
Bác {Năm} có một vườn cây trái rất lớn ở tỉnh {Bến Tre}.
Em và bạn {Hoàng Nam} được đi thăm {Văn Miếu} vào cuối tuần.
Chú {Hải} lái xe chở hàng từ {Lạng Sơn} vào {Nghệ An}.
Bạn {Thu Trang} vừa chuyển từ {Hải Phòng} về học cùng lớp em.
Cô {Mai} kể cho chúng em nghe về cố đô {Huế} và sông {Hương}.""".split("\n")

# vần: tiếng cần tìm|nghĩa (đề "Tìm một tiếng chứa vần ... có nghĩa là ...")
DEFS = {
    ("en", "eng"): ["len|sợi chế ra từ lông một số động vật, thường từ lông cừu, dùng để đan, dệt đồ giữ ấm",
                    "xẻng|dụng cụ có lưỡi sắt và cán dài, dùng để xúc đất, cát",
                    "sen|loài hoa mọc ở đầm, lá to tròn, được coi là quốc hoa của Việt Nam",
                    "kẻng|vật bằng kim loại, gõ vào để báo hiệu giờ giấc",
                    "đèn|đồ vật dùng để chiếu sáng",
                    "khen|nói lời tốt đẹp khi ai đó làm việc tốt",
                    "kèn|nhạc cụ thổi bằng miệng, phát ra tiếng"],
    ("an", "ang"): ["thang|đồ vật có nhiều bậc, dùng để trèo lên cao",
                    "bàn|đồ dùng có mặt phẳng, dùng để ngồi học, viết bài",
                    "vàng|màu của lúa chín, của hoa cúc, hoa mai",
                    "hang|chỗ sâu trong núi hoặc trong đất, thường là nơi ở của con vật",
                    "ngan|con vật nuôi giống con vịt nhưng to hơn",
                    "bạn|người cùng học, cùng chơi thân thiết với mình"],
    ("s", "x"): ["sông|dòng nước lớn, chảy dài qua nhiều làng mạc",
                 "sao|vật sáng lấp lánh trên bầu trời ban đêm",
                 "xanh|màu của lá cây non, của bầu trời trong",
                 "sữa|thức uống màu trắng, bổ dưỡng, thường lấy từ bò",
                 "xa|trái nghĩa với gần",
                 "sáng|trái nghĩa với tối"],
    ("l", "n"): ["nóng|trái nghĩa với lạnh",
                 "lạnh|trái nghĩa với nóng",
                 "nắng|ánh sáng của mặt trời chiếu xuống",
                 "lửa|thứ phát ra ánh sáng và hơi nóng khi cháy",
                 "non|trái nghĩa với già",
                 "lá|bộ phận màu xanh mọc ở cành cây"],
    ("ch", "tr"): ["trăng|vật sáng trên bầu trời ban đêm, tròn nhất vào ngày rằm",
                   "chổi|đồ dùng để quét nhà, quét sân",
                   "trống|nhạc cụ ở trường, đánh vào để báo giờ học",
                   "chim|con vật có cánh, có lông, biết bay và hót",
                   "tre|cây thân có đốt, mọc thành lũy quanh làng",
                   "chợ|nơi mọi người đến để mua bán hàng hóa"],
}

# ---------------------------------------------------------------- từ chỉ sự vật / hoạt động / đặc điểm
WORDS = {
    "s": "bàn học|ghế gỗ|cặp sách|quyển vở|bút chì|thước kẻ|cái chăn|nồi cơm|con mèo|con trâu|cây bàng|hoa hồng|dòng sông|ngọn núi|đám mây|mặt trời|nông dân|cô giáo|học sinh|bác sĩ|ngôi nhà|cánh đồng|con thuyền|chiếc lá|quả cam|bảng đen|sân trường|lớp học|xe đạp|máy tính|lá thư|áo khoác|đôi dép|tủ lạnh|cái chổi|quạt điện|con chim|hoa sen|bầu trời|con đường|con rắn",
    "h": "chạy nhảy|đọc sách|viết bài|quét nhà|nấu cơm|tưới cây|thả diều|chèo đò|đá bóng|nhảy dây|múa hát|học bài|chăn nuôi|cày ruộng|tập thể dục|vẽ tranh|tô màu|giặt quần áo|rửa bát|bay lượn|bơi lội|gặm cỏ|làm việc|chụp ảnh|lau bảng|xếp hàng|đá cầu|trồng cây|nhặt rau|gấp quần áo|kể chuyện|ca hát|chơi cờ|phát biểu|nấu nướng",
    "d": "xinh xắn|cao lớn|chăm chỉ|hiền lành|đỏ thắm|xanh biếc|vàng óng|thơm ngát|ngọt lịm|mềm mại|trắng trẻo|nhanh nhẹn|ngoan ngoãn|thú vị|ấm áp|dễ dàng|rực rỡ|tròn xoe|cao vút|rộng lớn|thông minh|vui vẻ|lễ phép|dũng cảm|sạch sẽ|nhỏ bé|mát mẻ|lạnh giá|nóng bức|tươi tốt|cứng rắn|chắc chắn|hiền hậu",
}
WORD_LABEL = {"s": "Từ ngữ chỉ sự vật", "h": "Từ ngữ chỉ hoạt động", "d": "Từ ngữ chỉ đặc điểm"}
WORD_SHORT = {"s": "sự vật", "h": "hoạt động", "d": "đặc điểm"}

# câu có đánh dấu từ chỉ hoạt động [h:] / đặc điểm [d:]
COUNT_SENT = """Mẹ [h:đan] chiếc khăn len [d:đỏ] rất [d:đẹp].
Chú mèo [d:nhỏ] [h:nằm] [h:sưởi] nắng bên hiên.
Bạn Lan [h:quét] nhà còn bạn Hoa [h:lau] bàn.
Bông hoa hồng [d:đỏ thắm] và [d:thơm ngát].
Em [h:đọc] sách rồi [h:viết] bài.
Quả cam [d:tròn], [d:vàng] và rất [d:ngọt].
Cô giáo [d:hiền hậu] [h:giảng] bài cho chúng em.
Ông [h:tưới] cây, bà [h:nhặt] rau, còn em [h:quét] sân.
Dòng sông [d:dài] và [d:rộng] chảy qua làng em.
Chiếc áo mới của em rất [d:xinh xắn].
Bé Na [d:ngoan ngoãn] [h:chào] ông bà.
Bạn Nam [d:cao] và [d:khỏe] nhất lớp.
Các bạn [h:nhảy dây] và [h:đá cầu] trong sân trường.
Cánh đồng lúa [d:rộng] và [d:vàng óng].
Mặt trời [d:đỏ rực] [h:nhô] lên sau dãy núi.
Em [h:giúp] mẹ [h:rửa] bát.
Chú chó [d:nhỏ] [h:chạy] ra [h:mừng] em.
Bà [h:kể] chuyện cho em [h:nghe].
Hồ nước [d:trong vắt] và [d:mát lạnh].
Chị em [h:tưới] hoa rồi [h:tỉa] lá.
Con voi [d:to] và [d:khỏe].
Bạn Minh [d:chăm chỉ] và [d:thông minh].
Bố [h:sửa] xe, mẹ [h:nấu] cơm.
Bầu trời [d:cao] và [d:xanh].
Những bông cúc [d:vàng] [h:nở] rộ trong vườn.
Đàn cá [h:bơi] dưới hồ nước [d:trong xanh].""".split("\n")

# câu theo mẫu: loại (g giới thiệu / h hoạt động / d đặc điểm) | loại chủ ngữ (p người, a con vật, t đồ vật, n nơi chốn/thiên nhiên) | chủ ngữ|vị ngữ
TYPED = """g|p|Bạn Lan|là lớp trưởng lớp em.
g|p|Bố em|là kĩ sư xây dựng.
g|n|Hà Nội|là thủ đô của nước Việt Nam.
g|t|Chiếc cặp này|là món quà sinh nhật bố tặng em.
g|p|Cô Hoa|là cô giáo chủ nhiệm lớp em.
g|n|Hoa phượng|là loài hoa gắn với tuổi học trò.
g|a|Con trâu|là người bạn của nhà nông.
g|n|Thư viện|là nơi chúng em đọc sách mỗi tuần.
g|t|Xoong nồi|là đồ dùng để nấu nướng trong gia đình.
g|t|Tủ lạnh|là đồ dùng giữ cho thức ăn tươi lâu.
g|t|Bút chì|là đồ dùng học tập em dùng để vẽ tranh.
g|p|Chú đầu bếp|là người nấu những món ăn ngon.
g|p|Bác sĩ|là người khám và chữa bệnh cho mọi người.
g|p|Chú công an|là người giữ gìn trật tự an toàn cho mọi người.
g|n|Sông Hồng|là con sông lớn chảy qua Hà Nội.
g|n|Tết Trung thu|là ngày hội của thiếu nhi.
g|n|Vịnh Hạ Long|là một danh lam thắng cảnh nổi tiếng.
g|a|Chú mèo Mun|là con vật nuôi em yêu quý nhất.
g|p|Bà nội|là người kể chuyện cổ tích hay nhất nhà em.
g|a|Gà trống|là chiếc đồng hồ báo thức của cả xóm.
g|t|Chiếc xe đạp|là người bạn đưa em đến trường mỗi ngày.
h|p|Bố em|đang sửa chiếc xe đạp ngoài sân.
h|p|Mẹ|nấu cơm trong bếp.
h|p|Các bạn nam|chơi đá cầu ở góc sân.
h|a|Chú chim sâu|bắt sâu cho những cây bưởi.
h|a|Đàn trâu|thung thăng gặm cỏ trên đê.
h|p|Em|giúp bà xâu kim.
h|p|Bác nông dân|đang gặt lúa trên đồng.
h|p|Chị Mai|quét nhà và lau bàn ghế.
h|p|Cô giáo|giảng bài cho chúng em.
h|p|Lũ trẻ|thả diều trên bãi cỏ.
h|a|Đàn cá|bơi lội tung tăng dưới hồ.
h|p|Bé Na|xếp sách vở gọn gàng vào cặp.
h|p|Chú bộ đội|đứng gác ngoài biên cương.
h|a|Những chú ong|hút mật trên những bông hoa.
h|p|Cả lớp|đang tập văn nghệ chào mừng ngày Nhà giáo Việt Nam.
h|p|Bạn Huy|đọc truyện tranh trong thư viện.
h|a|Mấy chú chim sẻ|nhảy nhót trên cành cây.
h|p|Bà|đang khâu lại chiếc áo cho em.
h|p|Bác thợ xây|đang xây ngôi nhà mới.
h|a|Đàn kiến|tha mồi về tổ.
h|a|Gà mẹ|dẫn đàn con đi kiếm mồi.
h|t|Chiếc quạt|quay vù vù trên trần nhà.
h|n|Dòng sông|uốn quanh xóm làng.
d|p|Đôi mắt em bé|tròn xoe, đen láy.
d|p|Mái tóc bà ngoại|đã lấm tấm sợi bạc.
d|p|Bàn tay mẹ|mềm mại và ấm áp.
d|n|Bầu trời mùa thu|cao và xanh ngắt.
d|a|Chú mèo con|nhỏ xíu, lông trắng muốt.
d|n|Những bông hoa hồng|đỏ thắm và thơm ngát.
d|n|Dòng sông quê em|hiền hòa, trong xanh.
d|n|Cánh đồng lúa|vàng óng như tấm thảm.
d|n|Sân trường em|rộng rãi và sạch sẽ.
d|p|Giọng nói của cô giáo|ấm áp, dịu dàng.
d|p|Bạn Minh|rất chăm chỉ và thông minh.
d|t|Quả bưởi|tròn trịa, căng mọng.
d|n|Ông mặt trời|đỏ rực như quả cầu lửa.
d|t|Chiếc áo mới của em|xinh xắn và ấm áp.
d|a|Con voi|to lớn và khỏe mạnh.
d|n|Nước hồ|trong vắt như gương.
d|a|Những chú gà con|nhỏ xinh, lông vàng như tơ.
d|n|Lá cây bàng|xanh mướt, to như chiếc quạt.
d|p|Em gái tôi|rất ngoan ngoãn và lễ phép.
d|a|Chú chó Mực|nhanh nhẹn và trung thành.
d|t|Hạt gạo quê em|trắng ngần, dẻo thơm.""".split("\n")
TYPE_NAME = {"g": "câu giới thiệu", "h": "câu nêu hoạt động", "d": "câu nêu đặc điểm"}
TYPE_Q = {"g": "Là gì?", "h": "Làm gì?", "d": "Thế nào?"}

# đoạn văn có gắn loại câu
TYPED_PARAS = """Bé Thu là em gái của tôi.[g] Đôi mắt Thu tròn xoe như hai hạt nhãn.[d] Mỗi sáng, Thu cùng mẹ đi chợ.[h] Tóc của Thu đen nhánh và mềm mại.[d]
Đây là con mèo Mun của nhà em.[g] Bộ lông của Mun đen mượt như nhung.[d] Mun thường nằm sưởi nắng bên thềm.[h] Đôi mắt Mun sáng như hai hòn bi ve.[d]
Cô Lan là cô giáo dạy Mĩ thuật của em.[g] Dáng người cô cao và thon thả.[d] Trong giờ học, cô hướng dẫn chúng em vẽ tranh.[h] Giọng nói của cô nhẹ nhàng, ấm áp.[d]
Ông nội em là bác sĩ đã nghỉ hưu.[g] Sáng nào ông cũng ra công viên tập thể dục.[h] Mái tóc ông bạc trắng như cước.[d] Buổi tối, ông dạy em chơi cờ.[h]
Trường em là Trường Tiểu học Hòa Bình.[g] Sân trường rộng rãi và thoáng mát.[d] Giờ ra chơi, chúng em chơi đá cầu, nhảy dây.[h] Những cây bàng trong sân xanh tốt quanh năm.[d]
Hà là bạn thân nhất của em.[g] Hà rất chăm chỉ và tốt bụng.[d] Hà thường giúp em giải những bài toán khó.[h] Cuối tuần, hai đứa cùng nhau đến thư viện đọc sách.[h]
Chú chó Vàng là con vật em yêu nhất.[g] Vàng rất nhanh nhẹn và thông minh.[d] Mỗi khi em đi học về, Vàng chạy ra vẫy đuôi mừng rỡ.[h] Ban đêm, Vàng canh giữ nhà cẩn thận.[h]
Mẹ em là công nhân nhà máy dệt.[g] Hằng ngày, mẹ dậy sớm nấu cơm cho cả nhà.[h] Đôi bàn tay mẹ thô ráp nhưng ấm áp.[d] Nụ cười của mẹ rất hiền hậu.[d]
Đà Lạt là thành phố của ngàn hoa.[g] Khí hậu Đà Lạt mát mẻ quanh năm.[d] Du khách đến đây ngắm hoa và chụp ảnh.[h] Những đồi thông xanh ngát, bạt ngàn.[d]
Bác Ba là người hàng xóm của nhà em.[g] Nước da của bác đen sạm vì nắng gió.[d] Mỗi lần đi biển về, bác lại cho em những con ốc đẹp.[h] Bác cười rất hiền.[d]""".split("\n")

ANTONYMS = """cao-thấp|to-nhỏ|dài-ngắn|nóng-lạnh|chăm chỉ-lười biếng|hiền lành-độc ác|nhanh-chậm|vui-buồn|sáng-tối|khỏe-yếu|rộng-hẹp|mới-cũ|sạch-bẩn|đúng-sai|béo-gầy|cứng-mềm|ngọt-đắng|dũng cảm-hèn nhát|thật thà-gian dối|khéo léo-vụng về|đông đúc-vắng vẻ|ồn ào-yên tĩnh|xa-gần|trước-sau|già-trẻ|đầy-vơi|nặng-nhẹ|thơm-thối|ngoan-hư|sớm-muộn""".split("|")
SYNONYMS = """chăm chỉ-siêng năng|to lớn-khổng lồ|xinh đẹp-xinh xắn|thật thà-trung thực|nhanh nhẹn-hoạt bát|vui vẻ-vui tươi|yêu thương-thương yêu|dũng cảm-gan dạ|chăm sóc-săn sóc|gọn gàng-ngăn nắp|đất nước-tổ quốc|cần cù-chịu khó|hiền lành-hiền hậu|bé nhỏ-nhỏ xíu|giúp đỡ-hỗ trợ|lễ phép-lễ độ|bạn bè-bè bạn|học trò-học sinh|thông minh-sáng dạ|siêng năng-cần cù""".split("|")

RIDDLES = """Con gì mào đỏ / Gáy ò ó o / Sáng sớm tinh mơ / Gọi người thức dậy?|con gà trống
Con gì ăn cỏ / Kéo cày giúp người / Sừng cong hai chiếc / Lưng rộng thênh thang?|con trâu
Cái gì hai bánh / Chạy bon bon bon / Đạp mạnh thì nhanh / Chở bé đến trường?|xe đạp
Con gì chăm chỉ / Tha mồi về hang / Đi thành hàng dài / Chẳng hề ngơi nghỉ?|con kiến
Hoa gì mọc ở dưới đầm / Gần bùn mà chẳng hôi tanh mùi bùn?|hoa sen
Con gì bốn chân / Hay sủa gâu gâu / Canh nhà ban đêm / Trung thành với chủ?|con chó
Cái gì có mặt / Mà chẳng có mồm / Tích tắc suốt ngày / Báo giờ cho bé?|đồng hồ
Con gì có cánh / Bay lượn vườn hoa / Hút mật làm ra / Chất ngọt thơm lừng?|con ong
Quả gì vỏ xanh / Ruột đỏ hạt đen / Mùa hè ăn mát?|dưa hấu
Cái gì trên trời / Ban ngày chói lọi / Sưởi ấm muôn nơi?|mặt trời
Con gì nhảy nhót / Thích ăn cà rốt / Tai dài mắt hồng?|con thỏ
Con gì sống ở dưới nước / Có vây có vảy / Bơi lội tung tăng?|con cá
Cái gì để viết / Ruột đen vỏ gỗ / Gọt nhọn mới dùng?|bút chì
Con gì kêu meo meo / Đêm đêm rình bắt chuột?|con mèo
Cây gì thân thẳng / Đốt đốt nối nhau / Lũy xanh quanh làng?|cây tre
Con gì mang mai / Bò chậm từng bước / Thi chạy thắng thỏ?|con rùa
Quả gì cong cong / Vàng ươm khi chín / Từng nải từng buồng?|quả chuối
Cái gì che mưa / Che nắng cho người / Xòe ra như nấm?|cái ô
Con gì mũi dài / Tai to như quạt / Chân như cột đình?|con voi
Cái gì trắng muốt / Viết lên bảng đen / Thành chữ cho em?|viên phấn
Con gì kêu ộp ộp / Nhảy nhót bờ ao / Báo mưa sắp đến?|con ếch
Hoa gì nở giữa mùa hè / Đỏ rực sân trường / Khi ve kêu râm ran?|hoa phượng
Con gì nho nhỏ / Kêu ve ve ve / Suốt cả mùa hè / Hát ca rộn rã?|con ve
Cái gì có ruột / Mà chẳng có lòng / Chở chữ trong lòng / Ai đọc cũng hay?|quyển sách""".split("\n")

SCENES = """👧📖🌳|Bạn nhỏ ngồi đọc sách dưới gốc cây.
🧒🪁🌾|Cậu bé thả diều trên cánh đồng.
👩‍🍳🍲|Mẹ đang nấu một nồi canh thơm phức.
🐃🌾👦|Cậu bé chăn trâu ngoài đồng lúa.
🌻🦋🏡|Đàn bướm bay rập rờn trên cánh đồng hoa hướng dương.
🌧️☂️👧|Bạn gái che ô đi dưới trời mưa.
🏫🎒👦👧|Các bạn nhỏ đeo cặp đến trường.
🐟🐟🌊|Đàn cá bơi lội tung tăng dưới nước.
🌕🏮👧👦|Các bạn nhỏ rước đèn dưới ánh trăng rằm.
🚲👦🌅|Cậu bé đạp xe trong buổi bình minh.
👨‍🌾🌾☀️|Bác nông dân gặt lúa dưới trời nắng.
🐓🌄|Chú gà trống gáy vang khi mặt trời mọc.
⛵🌊🏝️|Con thuyền ra khơi giữa biển xanh.
🧑‍🏫📚👧👦|Cô giáo đang giảng bài cho học sinh.
👵👧📕|Bà kể chuyện cổ tích cho cháu nghe.
⚽👦👦🌳|Các bạn nam chơi đá bóng trên bãi cỏ.
🌸🧧👨‍👩‍👧|Cả gia đình vui đón Tết bên cành hoa đào.
🐝🌼|Chú ong chăm chỉ hút mật hoa.
👦💧🌱|Cậu bé tưới nước cho cây non.
🐱🧶|Chú mèo con nghịch cuộn len.
🐶🦴🏠|Chú chó gặm khúc xương trước cửa nhà.
👧🎂🎈|Bạn gái thổi nến mừng sinh nhật.""".split("\n")

# đọc hiểu: đoạn||câu hỏi||A;B;C;D||đáp án đúng (0-3)||lời giải
READING = """Nhà Lan có một khu vườn nhỏ. Ông trồng nhiều cây ăn quả như bưởi, cam, ổi. Mỗi sáng, Lan cùng ông ra vườn tưới cây và bắt sâu.||Mỗi sáng, Lan cùng ông làm gì?||Tưới cây và bắt sâu;Hái quả và bán quả;Quét sân và nấu cơm;Đọc sách và vẽ tranh||0||Đoạn văn viết: "Mỗi sáng, Lan cùng ông ra vườn tưới cây và bắt sâu."
Hoa phượng nở đỏ rực cả sân trường. Tiếng ve kêu râm ran trên những tán lá. Học sinh chuẩn bị nghỉ hè.||Đoạn văn tả cảnh vào mùa nào?||Mùa xuân;Mùa hạ;Mùa thu;Mùa đông||1||Hoa phượng nở, ve kêu, học sinh sắp nghỉ hè là dấu hiệu của mùa hạ (mùa hè).
Gió heo may se lạnh. Lá vàng rơi xào xạc trên lối đi. Bầu trời cao và xanh ngắt. Mùi hoa sữa thơm nồng khắp phố.||Đoạn văn tả cảnh vào mùa nào?||Mùa xuân;Mùa hạ;Mùa thu;Mùa đông||2||Gió heo may, lá vàng rơi, hoa sữa thơm là những dấu hiệu của mùa thu.
Trời rét đậm. Những cơn gió bấc thổi ào ào. Cây bàng trơ trụi lá. Mọi người mặc áo ấm, quàng khăn kín cổ.||Đoạn văn tả cảnh vào mùa nào?||Mùa xuân;Mùa hạ;Mùa thu;Mùa đông||3||Trời rét, gió bấc, cây bàng trụi lá, mọi người mặc áo ấm là dấu hiệu của mùa đông.
Bầu trời ngày càng thêm xanh. Nắng vàng ấm áp. Cây cối đâm chồi, nảy lộc. Chim én bay về từng đàn.||Đoạn văn tả cảnh vào mùa nào?||Mùa thu;Mùa đông;Mùa hạ;Mùa xuân||3||Cây cối đâm chồi nảy lộc, chim én bay về là dấu hiệu của mùa xuân.
Chú Sóc có bộ lông màu nâu xám và cái đuôi to xù như chiếc chổi. Sóc nhảy nhót thoăn thoắt trên cành cây để tìm hạt dẻ.||Cái đuôi của chú Sóc được so sánh với gì?||Chiếc quạt;Chiếc chổi;Chiếc lá;Cành cây||1||Đoạn văn viết: "cái đuôi to xù như chiếc chổi".
Bé Hà rất thích đi học. Ở trường, Hà được cô giáo dạy đọc, dạy viết. Giờ ra chơi, Hà cùng các bạn chơi trò rồng rắn lên mây.||Giờ ra chơi, Hà chơi trò gì?||Nhảy dây;Rồng rắn lên mây;Đá cầu;Trốn tìm||1||Đoạn văn viết: "Giờ ra chơi, Hà cùng các bạn chơi trò rồng rắn lên mây."
Hôm nay mẹ bị ốm. Minh tự giác quét nhà, rửa bát. Minh còn rót nước mời mẹ uống thuốc. Mẹ rất vui vì Minh đã biết chăm sóc mẹ.||Câu chuyện cho thấy Minh là người như thế nào?||Ngoan ngoãn, biết quan tâm đến mẹ;Nhanh nhẹn, giỏi thể thao;Vui tính, hay nói đùa;Hiếu động, nghịch ngợm||0||Minh tự giác làm việc nhà và chăm sóc mẹ khi mẹ ốm, chứng tỏ Minh ngoan ngoãn, biết quan tâm đến mẹ.
Mỗi năm, khi mùa xuân về, đàn chim én lại bay về làng. Chúng chao liệng trên bầu trời trong xanh, báo hiệu một năm mới ấm áp.||Đàn chim én bay về làng báo hiệu điều gì?||Trời sắp mưa to;Mùa đông lạnh giá;Một năm mới ấm áp;Mùa lúa chín||2||Đoạn văn viết: "báo hiệu một năm mới ấm áp".
Con đường từ nhà em tới trường có hai hàng cây xà cừ. Những tán lá xanh rì che mát cả lối đi. Sáng nào em cũng nghe tiếng chim hót trên cây.||Hai bên đường từ nhà tới trường có cây gì?||Cây bàng;Cây phượng;Cây xà cừ;Cây bằng lăng||2||Đoạn văn viết: "có hai hàng cây xà cừ".
Bác Hồ rất yêu thiếu nhi. Bác thường gửi thư, gửi quà cho các cháu. Bác dặn các cháu phải chăm ngoan, học giỏi.||Bác Hồ dặn các cháu thiếu nhi điều gì?||Chăm ngoan, học giỏi;Chơi thật nhiều;Đi du lịch khắp nơi;Ăn thật nhiều quà||0||Đoạn văn viết: "Bác dặn các cháu phải chăm ngoan, học giỏi."
Trên cành cây, hai con chim sẻ đang làm tổ. Chúng tha từng cọng rơm, sợi cỏ khô về. Chẳng mấy chốc, chiếc tổ xinh xắn đã hoàn thành.||Chim sẻ dùng gì để làm tổ?||Cành cây to;Rơm và cỏ khô;Lá chuối;Bùn đất||1||Đoạn văn viết: "Chúng tha từng cọng rơm, sợi cỏ khô về."
Ngày Tết, nhà nào cũng gói bánh chưng. Bánh chưng hình vuông, gói bằng lá dong xanh. Bên trong có gạo nếp, đỗ xanh và thịt lợn.||Bánh chưng được gói bằng lá gì?||Lá chuối;Lá sen;Lá dong;Lá bàng||2||Đoạn văn viết: "gói bằng lá dong xanh".
Chú Gà Trống mỗi sáng đều dậy sớm, gáy ò ó o thật to. Tiếng gáy của chú đánh thức mọi người dậy đi làm, đi học.||Tiếng gáy của Gà Trống có tác dụng gì?||Đuổi lũ chuột;Đánh thức mọi người dậy;Gọi gà con về;Báo trời sắp mưa||1||Đoạn văn viết: "Tiếng gáy của chú đánh thức mọi người dậy đi làm, đi học."
Hồ Gươm nằm giữa lòng Hà Nội. Giữa hồ có Tháp Rùa cổ kính. Mặt hồ xanh như một tấm gương lớn.||Giữa Hồ Gươm có công trình nào?||Tháp Rùa;Chùa Một Cột;Văn Miếu;Lăng Bác||0||Đoạn văn viết: "Giữa hồ có Tháp Rùa cổ kính."
Thấy cụ già đứng chờ qua đường, Nam liền tới nắm tay cụ. Nam nhìn trước nhìn sau rồi cẩn thận dắt cụ sang bên kia đường. Cụ già cảm ơn Nam rối rít.||Nam đã làm việc tốt gì?||Nhặt được của rơi trả người đánh mất;Dắt cụ già qua đường;Giúp bạn học bài;Quét dọn lớp học||1||Nam "cẩn thận dắt cụ sang bên kia đường".
Bông hoa hướng dương có cánh vàng rực như những tia nắng. Lúc nào hoa cũng hướng về phía mặt trời.||Vì sao hoa có tên là hướng dương?||Vì hoa màu vàng;Vì hoa luôn hướng về phía mặt trời;Vì hoa mọc ở trong vườn;Vì hoa rất to||1||"Hướng dương" nghĩa là hướng về mặt trời; đoạn văn viết: "Lúc nào hoa cũng hướng về phía mặt trời."
Các chú bộ đội hải quân ngày đêm canh giữ biển đảo quê hương. Dù mưa bão, các chú vẫn vững vàng tay súng.||Các chú bộ đội hải quân làm nhiệm vụ gì?||Trồng cây gây rừng;Canh giữ biển đảo;Đánh bắt cá;Xây nhà cho dân||1||Đoạn văn viết: "ngày đêm canh giữ biển đảo quê hương".
Tuy đã già nhưng bà vẫn rất khỏe. Hằng ngày, bà dậy sớm tập thể dục, chăm vườn rau. Bà còn hay kể chuyện cổ tích cho các cháu.||Hằng ngày, bà dậy sớm để làm gì?||Nấu cơm cho cả nhà;Đi chợ mua thức ăn;Tập thể dục, chăm vườn rau;Đọc báo buổi sáng||2||Đoạn văn viết: "bà dậy sớm tập thể dục, chăm vườn rau".
Mèo con đi học rất muộn. Cô giáo hỏi, Mèo con nói dối là bị ốm. Sau đó, Mèo con thấy rất xấu hổ và xin lỗi cô.||Vì sao Mèo con thấy xấu hổ?||Vì bị ốm;Vì đã nói dối cô giáo;Vì bị điểm kém;Vì quên mang vở||1||Mèo con xấu hổ vì đã nói dối cô giáo.
Bạn Hùng có mái tóc ngắn, nước da rám nắng. Hùng rất giỏi môn bơi và thường đạt giải trong các cuộc thi của trường.||Hùng giỏi môn thể thao nào?||Bóng đá;Cầu lông;Bơi;Cờ vua||2||Đoạn văn viết: "Hùng rất giỏi môn bơi".
Buổi sáng ở chợ quê thật đông vui. Các cô bác bày bán rau tươi, cá tôm và hoa quả. Tiếng chào mời, trả giá rộn ràng khắp chợ.||Từ nào cho thấy chợ quê rất náo nhiệt?||tươi;rộn ràng;bày bán;buổi sáng||1||"Rộn ràng" gợi tả âm thanh vui vẻ, náo nhiệt của chợ.
Mỗi khi trời nắng to, cây bàng già trong sân trường lại xòe tán lá rộng che mát cho chúng em. Chúng em gọi cây bàng là chiếc ô khổng lồ.||Cây bàng được ví như cái gì?||Chiếc quạt;Chiếc ô khổng lồ;Người bạn;Ngôi nhà||1||Đoạn văn viết: "Chúng em gọi cây bàng là chiếc ô khổng lồ."
Vào ngày 20 tháng 11, chúng em tặng hoa và chúc mừng thầy cô giáo. Đó là ngày Nhà giáo Việt Nam.||Ngày 20 tháng 11 là ngày gì?||Ngày Quốc tế Thiếu nhi;Ngày Nhà giáo Việt Nam;Tết Trung thu;Ngày Quốc khánh||1||Đoạn văn viết: "Đó là ngày Nhà giáo Việt Nam."
Thỏ Trắng có đôi tai dài và cặp mắt hồng như hai viên ngọc. Thỏ thích ăn cà rốt và rau cải.||Đôi mắt của Thỏ Trắng được so sánh với gì?||Hai hòn bi;Hai viên ngọc;Hai ngôi sao;Hai hạt đậu||1||Đoạn văn viết: "cặp mắt hồng như hai viên ngọc".
Trong lớp, Mai luôn chú ý nghe giảng và hăng hái phát biểu. Về nhà, Mai làm bài tập đầy đủ rồi mới đi chơi.||Những từ ngữ nào cho thấy Mai chăm chỉ?||chú ý nghe giảng, hăng hái phát biểu, làm bài tập đầy đủ;đi chơi;về nhà;trong lớp||0||Các từ ngữ "chú ý nghe giảng, hăng hái phát biểu, làm bài tập đầy đủ" cho thấy Mai rất chăm chỉ.
Sau trận mưa rào, cây cối trong vườn như được tắm gội. Lá cây xanh bóng, những bông hoa càng thêm tươi thắm.||Sau trận mưa, cây cối trong vườn như thế nào?||Khô héo;Xanh tươi, sạch sẽ;Bị gãy đổ;Rụng hết lá||1||Cây cối "như được tắm gội", lá "xanh bóng", hoa "tươi thắm".
Lúc đầu, Tí rất sợ nước. Nhờ bố kiên nhẫn dạy, Tí đã mạnh dạn xuống hồ bơi. Bây giờ, Tí có thể bơi được một vòng hồ.||Nhờ đâu Tí biết bơi?||Nhờ bố kiên nhẫn dạy;Nhờ xem ti vi;Nhờ các bạn rủ;Nhờ đọc sách||0||Đoạn văn viết: "Nhờ bố kiên nhẫn dạy, Tí đã mạnh dạn xuống hồ bơi."
Ngày 1 tháng 6 là Ngày Quốc tế Thiếu nhi. Hôm ấy, trường em tổ chức nhiều trò chơi vui nhộn như kéo co, nhảy bao bố, bịt mắt bắt dê.||Trò chơi nào KHÔNG được nhắc đến trong đoạn văn?||Kéo co;Nhảy bao bố;Ô ăn quan;Bịt mắt bắt dê||2||Đoạn văn chỉ nhắc đến kéo co, nhảy bao bố, bịt mắt bắt dê. Ô ăn quan không có trong đoạn.
Chú Ếch Xanh ngồi trên lá sen, đôi mắt lồi to tròn. Khi trời sắp mưa, Ếch kêu ộp ộp vang khắp cánh đồng.||Ếch kêu ộp ộp khi nào?||Khi trời nắng;Khi trời sắp mưa;Khi ăn no;Khi đi ngủ||1||Đoạn văn viết: "Khi trời sắp mưa, Ếch kêu ộp ộp".
Em Phương có đôi má phúng phính, hồng hào. Đôi mắt em đen láy, lúc nào cũng cười tít. Ai gặp cũng muốn bế em.||Bé Phương được miêu tả là một em bé như thế nào?||Hiếu động, nghịch ngợm;Ngoan ngoãn, lễ phép;Đáng yêu, bụ bẫm;Nhanh nhẹn, hoạt bát||2||Má phúng phính, hồng hào, mắt đen láy, hay cười: bé Phương rất đáng yêu, bụ bẫm.
Hôm nay là ngày khai giảng. Sân trường rực rỡ cờ hoa. Các bạn học sinh mặc đồng phục mới, tươi cười chào nhau. Tiếng trống khai trường vang lên rộn rã.||Đoạn văn kể về sự kiện nào?||Ngày khai giảng;Buổi tổng kết năm học;Tết Trung thu;Ngày hội thể thao||0||Câu đầu tiên cho biết: "Hôm nay là ngày khai giảng."
Bạn Long có tính hay quên. Hôm thì Long quên khăn quàng, hôm thì quên vở bài tập. Từ khi biết chuẩn bị sách vở từ tối hôm trước, Long không còn quên đồ nữa.||Nhờ đâu Long không còn quên đồ?||Nhờ mẹ nhắc mỗi sáng;Nhờ chuẩn bị sách vở từ tối hôm trước;Nhờ các bạn mang giúp;Nhờ cô giáo cho mượn||1||Đoạn văn viết: “Từ khi biết chuẩn bị sách vở từ tối hôm trước, Long không còn quên đồ nữa.”""".split("\n")

# đoạn hội thoại để điền dấu câu: {dấu}
DIALOGUES = """Tan học{,} Nam chạy về khoe với bà{:}
- Bà ơi{,} hôm nay cháu được cô khen đấy ạ{!}
Bà mỉm cười hỏi{:}
- Cháu được khen vì điều gì thế{?}
- Vì cháu viết chữ đẹp ạ{.}
---
Sáng chủ nhật{,} Hoa hỏi bố{:}
- Bố ơi{,} hôm nay mình đi đâu chơi ạ{?}
Bố xoa đầu Hoa{:}
- Cả nhà mình về quê thăm ông bà nhé{!}
- Ôi{,} con thích quá{!}
---
Trong giờ ra chơi{,} Minh rủ Tuấn{:}
- Cậu có muốn chơi đá cầu với tớ không{?}
- Có chứ{!} Mình ra sân ngay thôi{.}
---
Mẹ đi làm về{,} Lan vội chạy ra{:}
- Con chào mẹ ạ{!}
- Chào con{.} Hôm nay con đi học có vui không{?}
- Vui lắm mẹ ạ{.}
---
Thấy bà xách giỏ nặng{,} Tú liền chạy tới{:}
- Bà để cháu xách giúp bà nhé{!}
- Cháu ngoan quá{!} Cảm ơn cháu{.}
---
Cô giáo hỏi cả lớp{:}
- Các em có biết thủ đô của nước ta là thành phố nào không{?}
Cả lớp đồng thanh{:}
- Thưa cô{,} đó là Hà Nội ạ{.}
---
Được về quê{,} Bảo hỏi ông{:}
- Ông ơi{,} con trâu này mấy tuổi rồi hả ông{?}
Ông cười hiền{:}
- Nó năm tuổi rồi cháu ạ{.}
---
Sáng nay{,} trời mưa to{.} Mẹ dặn em{:}
- Con nhớ mang áo mưa nhé{!}
- Vâng ạ{.} Con chào mẹ{!}
---
Thấy em gái khóc{,} An dỗ dành{:}
- Em đừng khóc nữa{!} Anh sẽ dán lại con diều cho em{.}
Em gái nín ngay và hỏi{:}
- Anh dán ngay bây giờ được không{?}
---
Giờ Tiếng Việt{,} cô giáo gọi Mai đọc bài{.} Mai đứng dậy đọc to{,} rõ ràng{.} Cô khen{:}
- Mai đọc hay lắm{!} Cả lớp vỗ tay khen bạn nào{!}""".split("\n---\n")

# ================================================================ BỔ SUNG: văn hóa – xã hội
IDIOMS += """Chân yếu tay *mềm*|sức khỏe yếu ớt
Đầu tắt mặt *tối*|làm việc vất vả, không có lúc nghỉ ngơi
Đông như *kiến*|rất đông người
Hiền như *đất*|rất hiền lành, không làm hại ai
Lên thác xuống *ghềnh*|trải qua nhiều nơi nguy hiểm, vất vả
Năm châu bốn *biển*|khắp mọi nơi trên thế giới
Quê cha đất *tổ*|nơi tổ tiên, ông bà sinh sống từ lâu đời
Nhường cơm sẻ *áo*|chia sẻ, giúp đỡ nhau lúc khó khăn
Tối lửa tắt *đèn*|lúc khó khăn, hoạn nạn
Yêu nước thương *nòi*|yêu Tổ quốc, thương đồng bào
Gan vàng dạ *sắt*|lòng dũng cảm, kiên định không gì lay chuyển
Vào sinh ra *tử*|trải qua nhiều trận chiến đấu nguy hiểm
Ếch ngồi đáy *giếng*|hiểu biết ít mà lại tưởng mình biết nhiều
Lá rụng về *cội*|dù đi đâu cũng nhớ về quê hương, nguồn cội
Mưa to gió *lớn*|thời tiết xấu, mưa gió dữ dội
Muôn hình muôn *vẻ*|rất nhiều dạng, nhiều kiểu khác nhau""".split("\n")

PROVERBS += """Chuồn chuồn bay thấp thì mưa, bay cao thì nắng, bay vừa thì *râm*.|kinh nghiệm đoán thời tiết qua cách bay của chuồn chuồn
Tháng bảy kiến bò, chỉ lo lại *lụt*.|kiến bò lên cao báo hiệu sắp có lũ lụt
Kiến cánh vỡ tổ bay ra, bão táp mưa sa gần *tới*.|thấy kiến cánh bay ra là sắp có mưa bão
Nắng tốt dưa, mưa tốt *lúa*.|trời nắng có lợi cho cây dưa, trời mưa có lợi cho cây lúa
Quạ tắm thì ráo, sáo tắm thì *mưa*.|kinh nghiệm đoán nắng mưa qua cách tắm của chim
Ăn chọn nơi, chơi chọn *bạn*.|cần biết chọn bạn tốt để chơi
Thất bại là mẹ thành *công*.|thất bại giúp ta rút kinh nghiệm để thành công
Thua keo này, bày keo *khác*.|thất bại không nản lòng, tiếp tục cố gắng
Người ta là hoa *đất*.|con người là quý giá nhất
Mất lòng trước, được lòng *sau*.|nói thật lúc đầu có thể mất lòng nhưng về sau được quý trọng
Một chữ cũng là thầy, nửa chữ cũng là *thầy*.|phải biết kính trọng người dạy mình dù chỉ một chút
Có làm thì mới có *ăn*.|phải chăm chỉ lao động mới có cái ăn""".split("\n")

VERSES += """CD|Thằng Bờm có cái quạt mo, / Phú ông xin đổi ba bò chín trâu. / Bờm rằng Bờm chẳng lấy trâu, / Phú ông xin đổi một xâu cá mè.
DD|Bao giờ cho đến tháng ba, / Ếch cắn cổ rắn tha ra ngoài đồng. / Hùm nằm cho lợn liếm lông, / Một chục quả hồng nuốt lão tám mươi.
CD|Ai ơi chớ bỏ ruộng hoang, / Bao nhiêu tấc đất tấc vàng bấy nhiêu. / Rủ nhau đi cấy đi cày, / Bây giờ khó nhọc có ngày phong lưu.""".split("\n")

# ca dao nói về địa danh : câu|địa phương
CD_PLACE = """Đồng Đăng có phố Kì Lừa, / Có nàng Tô Thị, có chùa Tam Thanh.|Lạng Sơn
Đường vô xứ Nghệ quanh quanh, / Non xanh nước biếc như tranh họa đồ.|Nghệ An
Rủ nhau xem cảnh Kiếm Hồ, / Xem cầu Thê Húc, xem chùa Ngọc Sơn.|Hà Nội
Đông Ba, Gia Hội hai cầu, / Ngó lên Diệu Đế bốn lầu hai chuông.|Huế
Đồng Tháp Mười cò bay thẳng cánh, / Nước Tháp Mười lấp lánh cá tôm.|Đồng Tháp
Ai về Bình Định mà coi, / Con gái Bình Định bỏ roi đi quyền.|Bình Định
Cần Thơ gạo trắng nước trong, / Ai đi đến đó lòng không muốn về.|Cần Thơ
Nhà Bè nước chảy chia hai, / Ai về Gia Định, Đồng Nai thì về.|TP Hồ Chí Minh
Dù ai đi ngược về xuôi, / Nhớ ngày giỗ Tổ mùng mười tháng ba.|Phú Thọ (Đền Hùng)
Vải Quang, húng Láng, ngổ Đầm, / Cá rô đầm Sét, sâm cầm hồ Tây.|Hà Nội""".split("\n")

# ca dao khuyên / ca ngợi điều gì : nhóm|câu|ý nghĩa
CD_MEAN = """unity|Bầu ơi thương lấy bí cùng, / Tuy rằng khác giống nhưng chung một giàn.|khuyên mọi người trong một nước phải đoàn kết, thương yêu nhau
unity|Nhiễu điều phủ lấy giá gương, / Người trong một nước phải thương nhau cùng.|khuyên người cùng một nước phải yêu thương, đùm bọc nhau
speak|Lời nói chẳng mất tiền mua, / Lựa lời mà nói cho vừa lòng nhau.|khuyên nói năng nhẹ nhàng, khéo léo để mọi người vui lòng
parent|Công cha như núi Thái Sơn, / Nghĩa mẹ như nước trong nguồn chảy ra.|ca ngợi công ơn to lớn của cha mẹ
rice|Ai ơi bưng bát cơm đầy, / Dẻo thơm một hạt đắng cay muôn phần.|nhắc ta quý trọng hạt gạo và công sức người nông dân
teacher|Muốn sang thì bắc cầu kiều, / Muốn con hay chữ thì yêu lấy thầy.|khuyên phải kính trọng, yêu quý thầy cô
root|Con người có tổ có tông, / Như cây có cội, như sông có nguồn.|nhắc ta luôn nhớ về tổ tiên, cội nguồn
grand|Ngó lên nuộc lạt mái nhà, / Bao nhiêu nuộc lạt nhớ ông bà bấy nhiêu.|bày tỏ lòng nhớ thương, biết ơn ông bà
bac|Tháp Mười đẹp nhất bông sen, / Việt Nam đẹp nhất có tên Bác Hồ.|ca ngợi, bày tỏ lòng kính yêu Bác Hồ
work|Rủ nhau đi cấy đi cày, / Bây giờ khó nhọc có ngày phong lưu.|khuyên chăm chỉ lao động thì sau này sẽ có cuộc sống đầy đủ
sib|Anh em như thể tay chân, / Rách lành đùm bọc, dở hay đỡ đần.|khuyên anh chị em phải thương yêu, giúp đỡ nhau
land|Ai ơi chớ bỏ ruộng hoang, / Bao nhiêu tấc đất tấc vàng bấy nhiêu.|khuyên quý trọng đất đai, chăm chỉ cấy cày""".split("\n")

# đặc sản : món|địa phương (mỗi địa phương chỉ xuất hiện một lần)
FOODS = """Cốm làng Vòng|Hà Nội
Bún bò|Huế
Mì Quảng|Quảng Nam
Bánh đậu xanh|Hải Dương
Nem chua|Thanh Hóa
Kẹo dừa|Bến Tre
Cà phê|Buôn Ma Thuột
Nước mắm|Phú Quốc
Vải thiều|Bắc Giang
Nhãn lồng|Hưng Yên
Chè (trà) Tân Cương|Thái Nguyên
Bánh pía|Sóc Trăng
Bánh cáy|Thái Bình
Bánh tráng phơi sương|Tây Ninh
Xoài cát Hòa Lộc|Tiền Giang
Cơm tấm|TP Hồ Chí Minh
Dâu tây|Đà Lạt
Sữa bò|Mộc Châu
Chả mực|Hạ Long
Thanh long|Bình Thuận
Nho|Ninh Thuận
Kẹo cu đơ|Hà Tĩnh
Bưởi Năm Roi|Vĩnh Long
Bánh đa cua|Hải Phòng
Bánh khọt|Vũng Tàu
Hồng không hạt|Bắc Kạn""".split("\n")

# danh lam thắng cảnh, di tích : tên|địa phương
LANDMARKS = """Vịnh Hạ Long|Quảng Ninh
Chùa Một Cột|Hà Nội
Văn Miếu – Quốc Tử Giám|Hà Nội
Hồ Gươm|Hà Nội
Lăng Chủ tịch Hồ Chí Minh|Hà Nội
Khu du lịch Tràng An|Ninh Bình
Đỉnh Phan-xi-păng|Lào Cai
Thác Bản Giốc|Cao Bằng
Hang Pác Bó|Cao Bằng
Đền Hùng|Phú Thọ
Bến Nhà Rồng|TP Hồ Chí Minh
Chợ Bến Thành|TP Hồ Chí Minh
Cầu Rồng|Đà Nẵng
Ngũ Hành Sơn|Đà Nẵng
Đại Nội (Kinh thành Huế)|Huế
Chợ nổi Cái Răng|Cần Thơ
Mũi Cà Mau|Cà Mau
Hồ Xuân Hương|Lâm Đồng
Núi Bà Đen|Tây Ninh
Ải Chi Lăng|Lạng Sơn
Hồ Núi Cốc|Thái Nguyên""".split("\n")

# vùng miền: tên|miền (0 Bắc, 1 Trung, 2 Nam)
REGIONS = """Hà Nội|0
Hải Phòng|0
Lạng Sơn|0
Cao Bằng|0
Lào Cai|0
Quảng Ninh|0
Thái Nguyên|0
Huế|1
Đà Nẵng|1
Nghệ An|1
Hà Tĩnh|1
Quảng Ngãi|1
Khánh Hòa|1
Quảng Trị|1
TP Hồ Chí Minh|2
Cần Thơ|2
Cà Mau|2
An Giang|2
Đồng Tháp|2
Vĩnh Long|2
Tây Ninh|2""".split("\n")
REGION_NAMES = ["Miền Bắc", "Miền Trung", "Miền Nam"]

# anh hùng dân tộc : tên|việc làm
HEROES = """Hai Bà Trưng|lãnh đạo cuộc khởi nghĩa chống quân Hán vào năm 40
Bà Triệu|nói câu: “Tôi muốn cưỡi cơn gió mạnh, đạp luồng sóng dữ, chém cá kình ở biển Đông…”
Ngô Quyền|đánh tan quân Nam Hán trên sông Bạch Đằng năm 938 bằng trận địa cọc gỗ
Đinh Bộ Lĩnh|thuở nhỏ lấy bông lau làm cờ tập trận, lớn lên dẹp loạn 12 sứ quân
Lý Công Uẩn|dời đô từ Hoa Lư ra thành Đại La và đặt tên là Thăng Long (năm 1010)
Lý Thường Kiệt|chỉ huy quân dân nhà Lý đánh thắng quân Tống, gắn với bài thơ “Nam quốc sơn hà”
Trần Hưng Đạo|chỉ huy quân dân nhà Trần đánh thắng quân Nguyên Mông, làm nên chiến thắng Bạch Đằng năm 1288
Trần Quốc Toản|tức giận bóp nát quả cam, giương cờ thêu sáu chữ “Phá cường địch, báo hoàng ân”
Lê Lợi|lãnh đạo khởi nghĩa Lam Sơn, gắn với truyền thuyết trả gươm cho Rùa Vàng ở Hồ Gươm
Quang Trung – Nguyễn Huệ|đại phá quân Thanh vào mùa xuân năm 1789
Thánh Gióng|vươn vai thành tráng sĩ, cưỡi ngựa sắt, nhổ tre đánh tan giặc Ân (truyền thuyết)
Kim Đồng|anh hùng thiếu niên ở Cao Bằng, đội trưởng đội Nhi đồng cứu quốc đầu tiên
Võ Thị Sáu|nữ anh hùng hi sinh ở Côn Đảo khi mới 19 tuổi
Võ Nguyên Giáp|vị Đại tướng chỉ huy chiến dịch Điện Biên Phủ năm 1954
Phan Đình Giót|lấy thân mình lấp lỗ châu mai trong chiến dịch Điện Biên Phủ
Bế Văn Đàn|lấy thân mình làm giá súng cho đồng đội bắn
Tô Vĩnh Diện|lấy thân mình chèn pháo để cứu khẩu pháo khỏi lao xuống vực
Lý Tự Trọng|thanh niên yêu nước nói: “Con đường của thanh niên chỉ có thể là con đường cách mạng”
Vừ A Dính|thiếu niên dân tộc Hmông dũng cảm làm liên lạc, hi sinh khi mới 15 tuổi
Hồ Chí Minh|đọc bản Tuyên ngôn Độc lập khai sinh nước Việt Nam Dân chủ Cộng hòa ngày 2/9/1945""".split("\n")

# con vật theo nơi sống
LIVE_LAND = "con bò|con gà|con hổ|con thỏ|con voi|con ngựa|con mèo|con chó|con dê|con hươu".split("|")
LIVE_WATER = "con cá chép|con tôm|con cua|con mực|con cá heo|con ốc|con sứa|con bạch tuộc|con cá voi|con sao biển".split("|")

# kiến thức Tự nhiên – Xã hội, ngày lễ, đất nước : câu hỏi|đáp án đúng|sai1;sai2;sai3|lời giải
KNOW = """Gia đình gồm bố mẹ và các con là gia đình mấy thế hệ?|Hai thế hệ|Một thế hệ;Ba thế hệ;Bốn thế hệ|Bố mẹ là một thế hệ, các con là một thế hệ nữa: gia đình hai thế hệ. Có thêm ông bà là gia đình ba thế hệ.
Gia đình gồm ông bà, bố mẹ và các con là gia đình mấy thế hệ?|Ba thế hệ|Một thế hệ;Hai thế hệ;Năm thế hệ|Ông bà, bố mẹ, các con là ba thế hệ cùng chung sống.
Khi đèn tín hiệu giao thông chuyển sang màu đỏ, người đi đường phải làm gì?|Dừng lại|Đi tiếp;Đi nhanh hơn;Bấm còi rồi đi|Đèn đỏ: dừng lại; đèn vàng: đi chậm lại; đèn xanh: được đi.
Đèn tín hiệu giao thông màu nào cho phép người đi đường được đi?|Màu xanh|Màu đỏ;Màu vàng;Màu tím|Đèn xanh: được đi; đèn vàng: chậm lại; đèn đỏ: dừng lại.
Khi ngồi sau xe máy, em cần làm gì để giữ an toàn?|Đội mũ bảo hiểm và ngồi ngay ngắn|Đứng lên yên xe;Vung tay chân ra ngoài;Không cần đội mũ|Ngồi sau xe máy phải đội mũ bảo hiểm, ngồi ngay ngắn, bám chắc người ngồi trước.
Khi đi bộ qua đường, em nên đi ở đâu?|Trên vạch kẻ đường dành cho người đi bộ|Giữa lòng đường;Chỗ có nhiều xe đang chạy;Bất cứ chỗ nào|Đi bộ qua đường phải đi trên vạch kẻ dành cho người đi bộ và quan sát kĩ.
Cơ quan nào giúp chúng ta thở?|Cơ quan hô hấp|Cơ quan vận động;Cơ quan bài tiết nước tiểu;Cơ quan tiêu hóa|Mũi, khí quản, phế quản, phổi thuộc cơ quan hô hấp, giúp ta thở.
Bộ phận nào thuộc cơ quan hô hấp?|Phổi|Thận;Bàng quang;Xương|Phổi là bộ phận của cơ quan hô hấp.
Cơ quan vận động gồm những bộ phận nào?|Bộ xương và hệ cơ|Mũi và phổi;Thận và bàng quang;Mắt và tai|Bộ xương và hệ cơ tạo thành cơ quan vận động, giúp cơ thể cử động.
Thận là bộ phận của cơ quan nào?|Cơ quan bài tiết nước tiểu|Cơ quan hô hấp;Cơ quan vận động;Cơ quan tiêu hóa|Thận lọc máu tạo thành nước tiểu, thuộc cơ quan bài tiết nước tiểu.
Việc làm nào giúp phòng bệnh đường hô hấp?|Đeo khẩu trang khi ra đường nhiều bụi|Chơi ở nơi nhiều khói bụi;Mặc áo mỏng khi trời rét;Không rửa tay trước khi ăn|Đeo khẩu trang, giữ ấm cơ thể, tránh khói bụi giúp phòng bệnh đường hô hấp.
Việc làm nào giúp cơ quan vận động phát triển tốt?|Tập thể dục và ngồi học đúng tư thế|Ngồi cong lưng khi viết;Mang cặp quá nặng;Nằm xem ti vi cả ngày|Tập thể dục, ngồi đúng tư thế, ăn uống đủ chất giúp xương và cơ khỏe mạnh.
Con vật nào sống dưới nước?|Con cá chép|Con hổ;Con gà;Con thỏ|Cá chép sống dưới nước; hổ, gà, thỏ sống trên cạn.
Con vật nào sống trên cạn?|Con ngựa|Con cá heo;Con mực;Con sứa|Ngựa sống trên cạn; cá heo, mực, sứa sống dưới nước.
Cây nào sống dưới nước?|Cây sen|Cây xoài;Cây bàng;Cây xương rồng|Cây sen sống ở ao, hồ, đầm.
Cây xương rồng thường sống ở nơi như thế nào?|Nơi khô hạn, ít nước|Dưới ao hồ;Ngập trong nước;Dưới đáy biển|Xương rồng chịu được khô hạn nên sống được ở nơi ít nước như sa mạc.
Bộ phận nào của cây hút nước và chất khoáng từ đất?|Rễ cây|Lá cây;Hoa;Quả|Rễ cây hút nước và chất khoáng từ đất để nuôi cây.
Ở miền Bắc nước ta, một năm có mấy mùa?|Bốn mùa: xuân, hạ, thu, đông|Hai mùa;Ba mùa;Chỉ một mùa|Miền Bắc có bốn mùa; miền Nam có hai mùa là mùa mưa và mùa khô.
Ở miền Nam nước ta có những mùa nào?|Mùa mưa và mùa khô|Xuân, hạ, thu, đông;Chỉ có mùa đông;Mùa xuân và mùa thu|Miền Nam có hai mùa rõ rệt: mùa mưa và mùa khô.
Mặt Trời mọc ở phương nào?|Phương Đông|Phương Tây;Phương Nam;Phương Bắc|Mặt Trời mọc ở phương Đông và lặn ở phương Tây.
Mặt Trời lặn ở phương nào?|Phương Tây|Phương Đông;Phương Nam;Phương Bắc|Mặt Trời mọc ở phương Đông và lặn ở phương Tây.
Khi có bão, em nên làm gì?|Ở trong nhà, tránh xa cửa kính và cây to|Ra ngoài chơi;Đứng dưới gốc cây to;Đi tắm sông|Khi có bão cần ở trong nhà an toàn, tránh xa cửa kính, cây to, cột điện.
Thiên tai nào làm ngập nước nhà cửa, ruộng đồng?|Lũ lụt|Cầu vồng;Nắng ấm;Gió nhẹ|Lũ lụt làm nước dâng cao, ngập nhà cửa, ruộng đồng.
Trời nắng gắt, khi ra đường em cần làm gì?|Đội mũ nón, mặc áo chống nắng|Đi chân đất;Không đội mũ;Chơi giữa trời nắng thật lâu|Đội mũ nón, mặc áo chống nắng giúp tránh bị say nắng.
Việc làm nào giúp giữ vệ sinh trường lớp?|Bỏ rác đúng nơi quy định|Vẽ bậy lên tường;Xả rác ra sân;Bẻ cành cây|Bỏ rác đúng nơi quy định giúp trường lớp luôn sạch đẹp.
Người đứng đầu nhà trường là ai?|Thầy (cô) hiệu trưởng|Bác bảo vệ;Cô lao công;Bạn lớp trưởng|Hiệu trưởng là người đứng đầu, quản lí nhà trường.
Ngày Quốc khánh nước Cộng hòa xã hội chủ nghĩa Việt Nam là ngày nào?|Ngày 2 tháng 9|Ngày 20 tháng 11;Ngày 1 tháng 6;Ngày 8 tháng 3|Ngày 2/9/1945, Bác Hồ đọc bản Tuyên ngôn Độc lập tại Quảng trường Ba Đình.
Ngày Quốc tế Thiếu nhi là ngày nào?|Ngày 1 tháng 6|Ngày 2 tháng 9;Ngày 20 tháng 11;Ngày 8 tháng 3|Ngày 1/6 hằng năm là Ngày Quốc tế Thiếu nhi.
Ngày Nhà giáo Việt Nam là ngày nào?|Ngày 20 tháng 11|Ngày 1 tháng 6;Ngày 2 tháng 9;Ngày 8 tháng 3|Ngày 20/11 hằng năm là Ngày Nhà giáo Việt Nam.
Ngày Quốc tế Phụ nữ là ngày nào?|Ngày 8 tháng 3|Ngày 1 tháng 6;Ngày 20 tháng 11;Ngày 2 tháng 9|Ngày 8/3 hằng năm là Ngày Quốc tế Phụ nữ.
Tết Trung thu vào ngày nào?|Rằm tháng Tám âm lịch|Mùng 1 tháng Giêng âm lịch;Mùng 10 tháng Ba âm lịch;Rằm tháng Giêng âm lịch|Tết Trung thu là ngày rằm (15) tháng Tám âm lịch, là Tết của thiếu nhi.
Ngày Giỗ Tổ Hùng Vương là ngày nào?|Mùng 10 tháng Ba âm lịch|Rằm tháng Tám âm lịch;Mùng 1 tháng Giêng âm lịch;Mùng 5 tháng Năm âm lịch|“Dù ai đi ngược về xuôi, Nhớ ngày giỗ Tổ mùng mười tháng ba.”
Tết Nguyên đán bắt đầu vào ngày nào?|Mùng 1 tháng Giêng âm lịch|Rằm tháng Tám âm lịch;Mùng 10 tháng Ba âm lịch;Ngày 1 tháng 6|Tết Nguyên đán bắt đầu từ mùng 1 tháng Giêng âm lịch.
Món bánh truyền thống của người Việt trong ngày Tết là gì?|Bánh chưng, bánh tét|Bánh trung thu;Bánh mì;Bánh kem|Ngày Tết, người Việt gói bánh chưng (miền Bắc), bánh tét (miền Nam).
Thủ đô của nước Việt Nam là thành phố nào?|Hà Nội|TP Hồ Chí Minh;Đà Nẵng;Huế|Hà Nội là thủ đô của nước Việt Nam.
Thành phố nào mang tên Bác Hồ?|Thành phố Hồ Chí Minh|Hà Nội;Hải Phòng;Cần Thơ|Năm 1976, thành phố Sài Gòn được đổi tên thành Thành phố Hồ Chí Minh.
Lá cờ Tổ quốc Việt Nam có hình gì?|Nền đỏ, ở giữa có ngôi sao vàng năm cánh|Nền xanh, ngôi sao trắng;Nền vàng, ngôi sao đỏ;Nền trắng, ngôi sao đỏ|Quốc kì Việt Nam: nền đỏ, ở giữa có ngôi sao vàng năm cánh.
Quốc ca Việt Nam là bài hát nào?|Tiến quân ca|Em yêu trường em;Quê hương tươi đẹp;Bàn tay mẹ|Quốc ca Việt Nam là bài “Tiến quân ca” của nhạc sĩ Văn Cao.
Nước Việt Nam có bao nhiêu dân tộc anh em?|54 dân tộc|45 dân tộc;64 dân tộc;34 dân tộc|Việt Nam có 54 dân tộc anh em cùng chung sống.
Đỉnh núi cao nhất Việt Nam là đỉnh nào?|Phan-xi-păng|Núi Bà Đen;Ba Vì;Lang Biang|Đỉnh Phan-xi-păng (Lào Cai) được gọi là “nóc nhà Đông Dương”.
Sông nào chảy qua thủ đô Hà Nội?|Sông Hồng|Sông Hương;Sông Hàn;Sông Sài Gòn|Sông Hồng chảy qua Hà Nội; sông Hương ở Huế, sông Hàn ở Đà Nẵng.
Sông Hương chảy qua thành phố nào?|Huế|Hà Nội;Đà Nẵng;Cần Thơ|Sông Hương và núi Ngự là biểu tượng của Huế.
Nơi cực Nam của Tổ quốc là đâu?|Mũi Cà Mau|Mũi Né;Vịnh Hạ Long;Đỉnh Phan-xi-păng|Mũi Cà Mau là điểm cực Nam trên đất liền của nước ta.
Số điện thoại gọi cứu hỏa là số nào?|114|113;115;111|114: cứu hỏa; 113: công an; 115: cấp cứu y tế; 111: tổng đài bảo vệ trẻ em.
Số điện thoại gọi cấp cứu y tế là số nào?|115|113;114;111|115: cấp cứu y tế; 113: công an; 114: cứu hỏa.
Khi người lạ rủ đi chơi hoặc cho quà, em nên làm gì?|Từ chối và báo ngay cho bố mẹ, thầy cô|Đi theo ngay;Nhận quà rồi đi theo;Giữ bí mật không kể với ai|Không đi theo, không nhận quà của người lạ; báo ngay cho người lớn tin cậy.
Khi gặp người lớn tuổi, em cần làm gì?|Lễ phép chào hỏi|Làm như không thấy;Chạy đi chỗ khác;Trêu chọc|Gặp người lớn tuổi cần lễ phép chào hỏi.
Loài vật nào được gọi là “chúa sơn lâm”?|Con hổ|Con voi;Con khỉ;Con gấu|Hổ được gọi là “chúa sơn lâm” (chúa tể rừng xanh).
Thức ăn chính của trâu, bò là gì?|Cỏ|Thịt;Cá;Sâu bọ|Trâu, bò ăn cỏ, rơm.
Bộ phận nào giúp cá bơi được dưới nước?|Vây và đuôi|Chân;Cánh;Mỏ|Cá dùng vây và đuôi để bơi.
Loài chim nào thường bay về báo hiệu mùa xuân?|Chim én|Chim cú mèo;Chim cánh cụt;Chim đà điểu|Chim én bay về báo hiệu mùa xuân đến.
Con vật nào được nuôi trong gia đình?|Con mèo|Con hổ;Con sư tử;Con báo|Mèo là vật nuôi; hổ, sư tử, báo là động vật hoang dã.""".split("\n")

# ---------------------------------------------------------------- ÂM ĐẦU
# {x} đánh dấu âm đầu cần điền; mỗi dòng một từ/cụm từ (viết đúng)
AD_WORDS = """{tr}ong {tr}ẻo|{ch}ăm {ch}ỉ|{tr}ăng {tr}òn|{ch}ói {ch}ang|{tr}ò {ch}uyện|{ch}ia sẻ|{tr}ái cây|{ch}ợ quê|{tr}ường học|{ch}ú {ch}ó|{tr}ống {tr}ường|{ch}iếc lá|{tr}ật tự|{ch}im sẻ|cây {tr}e|{ch}ăn {tr}âu|{tr}ung thực|{ch}e {ch}ở|{tr}ồng cây|{ch}ạy nhảy|{tr}ò {ch}ơi|quả {ch}anh|{tr}anh vẽ|{ch}ân thành|{tr}ìu mến|{ch}ậm {ch}ạp|{tr}ẻ em|{ch}ào hỏi|{tr}òn xoe|cái {ch}ổi|{tr}ứng gà|{ch}ùm nho
{s}ạch {s}ẽ|{x}anh {x}ao|{x}inh {x}ắn|{s}áng {s}ủa|{s}ông {s}uối|{x}e đạp|{s}ân trường|{x}ôn {x}ao|ngôi {s}ao|{s}ách vở|{x}óm làng|{s}ung {s}ướng|{x}a {x}ôi|{s}iêng năng|{x}ếp hàng|{s}ữa tươi|{x}ào rau|hoa {s}en|màu {s}ắc|{x}ây nhà|{s}ương mù|{x}ấu hổ|{s}ẵn {s}àng|mùa {x}uân|{s}óng biển|{x}ôi gấc|{s}ấm {s}ét|{x}ích đu|{s}ợi chỉ|cây {x}oài|chim {s}áo|{x}em phim|{s}ửa {s}oạn
{r}ộn {r}àng|{gi}ản {d}ị|{d}ịu {d}àng|{r}ực {r}ỡ|{gi}a đình|{d}ạy {d}ỗ|{gi}ọt mưa|{r}eo hò|{d}a {d}ẻ|rau {r}ăm|{gi}ó {r}ét|{d}ũng cảm|tờ {gi}ấy|khu {r}ừng|{d}òng sông|{gi}àu có|{r}ửa tay|{d}ễ thương|{gi}ỏi {gi}ang|cái {r}ổ|{d}ưa hấu|{gi}ường ngủ|{r}ơm {r}ạ|{d}ọn {d}ẹp|{gi}ặt quần áo|{r}ạng {r}ỡ|{d}ặn {d}ò|{gi}úp đỡ|con {r}ùa|con {d}ế|{gi}ày {d}ép|{r}ộng {r}ãi|{d}uyên {d}áng|{gi}ờ học|{r}ắn {r}ỏi
{n}ắng {n}óng|{l}o {l}ắng|{n}ông dân|{l}ấp {l}ánh|{l}ung {l}inh|{n}ồi {n}iêu|{l}á cây|{n}ước {n}on|{l}ũ {l}ụt|{n}ết {n}a|{l}ặng {l}ẽ|{n}òng {n}ọc|{l}ong {l}anh|{n}o {n}ê|{l}ười biếng|{n}ặng {n}ề|{l}eo {n}úi|{n}ăm {n}ay|{l}àng quê|{n}àng tiên|{l}ớp học|{n}ụ cười|{l}ên {n}ương|{l}ễ phép|{n}on {n}ớt|{l}uyện tập|{n}ấu cơm|{l}ạnh {l}ẽo|{n}ằm ngủ|con {l}ợn|{n}ón {l}á|{l}ưỡi {l}iềm|{n}áo nhiệt
{c}on {k}iến|{c}ây {c}ầu|{k}ẹo dẻo|cái {k}éo|{k}ể chuyện|con {c}á|{k}ính mắt|{c}ỏ {c}ây|{k}ì lạ|{c}ái {k}im|{c}ặp sách|{k}ẻ vở|thước {k}ẻ|{c}on {c}ua|{k}iên nhẫn
{gh}ế {g}ỗ|con {g}à|{gh}i nhớ|{g}ồ {gh}ề|{gh}ép hình|{g}ấu bông|{g}ọn {g}àng|bàn {gh}ế|{gh}en tị|{g}ặp {g}ỡ|{gh}é thăm|{g}ối ôm|con {gh}ẹ
{ngh}ỉ {ng}ơi|{ng}ôi nhà|{ngh}e {ng}óng|{ng}õ nhỏ|{ngh}ề {ngh}iệp|{ng}ọt {ng}ào|suy {ngh}ĩ|con {ng}ựa|{ngh}iêng {ng}ả|{ng}ạc nhiên|{ngh}é con|{ng}ăn nắp|củ {ngh}ệ|{ng}oan {ng}oãn""".replace("\n", "|").split("|")

AD_SENT = """Đêm {Tr}ung thu, {tr}ăng {tr}òn sáng vằng vặc.
Mẹ {ch}ở em đến {tr}ường bằng xe đạp.
Giờ ra chơi, các bạn {ch}ơi {tr}ò kéo co rất vui.
Bà {tr}ồng một luống rau cải {tr}ong vườn.
Em {ch}ăm {ch}ỉ luyện viết {ch}ữ đẹp.
Tiếng {tr}ống {tr}ường vang lên, chúng em xếp hàng vào lớp.
Chú {ch}im sẻ đậu {tr}ên cành {tr}e.
Bầu {tr}ời {tr}ong xanh, ông mặt {tr}ời {ch}iếu sáng {ch}ói {ch}ang.
Mùa {x}uân, cây cối đâm chồi {x}anh mơn mởn.
Em gấp {s}ách vở {x}ếp gọn gàng vào cặp.
Buổi {s}áng, {s}ương mù phủ trắng cả {x}óm làng.
Bố {s}ửa chiếc {x}e đạp cho em.
Hoa {s}en trong đầm tỏa hương thơm ngát.
{S}ân trường {s}ạch {s}ẽ, hàng cây {x}anh mát.
Mẹ nấu {x}ôi và rót {s}ữa cho em.
Bạn Lan rất {x}inh {x}ắn và {s}iêng năng.
Cơn {gi}ó thổi làm hàng {r}ào {r}ung {r}inh.
Cô giáo {d}ạy em biết {gi}úp đỡ bạn bè.
Mẹ {d}ặn em {r}ửa tay trước khi ăn.
Những {gi}ọt mưa {r}ơi tí tách trên mái nhà.
{Gi}a đình em cùng nhau {d}ọn {d}ẹp nhà cửa đón Tết.
Chú {d}ế mèn có đôi càng {r}ất khỏe.
Bà em sống {gi}ản {d}ị và rất {d}ịu {d}àng.
Khu {r}ừng {r}ộn {r}àng tiếng chim hót.
Trời {n}ắng {n}óng, em đội {n}ón khi ra đường.
Mặt hồ {l}ấp {l}ánh dưới ánh {n}ắng.
Bà {n}ấu một {n}ồi canh cua thật ngon.
Chúng em {l}eo {n}úi cùng thầy cô.
Mẹ {l}o {l}ắng khi em bị ốm.
Bạn Nam {l}uôn {l}ễ phép với người {l}ớn.
Đàn {n}òng {n}ọc bơi {l}ội dưới ao.
{L}àng quê em {n}ằm bên dòng sông.
Con {k}iến bò trên {c}ành cây.
Em ngồi {ngh}e bà {k}ể chuyện cổ tích.
Bố đóng một chiếc {gh}ế {g}ỗ thật đẹp.
{Ngh}ỉ hè, em về quê thăm ông bà.
Chú {g}à trống {g}áy vang buổi sáng.
Thước {k}ẻ, {c}ặp sách được em xếp {g}ọn {g}àng.""".split("\n")

# Bộ đề 2: thay các ngân hàng cố định bằng nội dung mới
from banks_new import *  # noqa
