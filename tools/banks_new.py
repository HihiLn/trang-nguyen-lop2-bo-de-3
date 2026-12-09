# -*- coding: utf-8 -*-
"""Nội dung mới cho Bộ đề 3 (ghi đè các ngân hàng cố định trong banks.py)."""

SENTENCES = """Mỗi sáng, ông em thường ra công viên tập dưỡng sinh.
Những chú chim én chao liệng trên bầu trời mùa xuân.
Cô giáo dặn chúng em phải giữ gìn vệ sinh lớp học.
Bác thợ mộc đang đóng một chiếc tủ gỗ rất đẹp.
Trên cành cây cao, chú sóc nhỏ đang ôm hạt dẻ.
Cả lớp em háo hức chuẩn bị cho buổi văn nghệ cuối năm.
Mẹ dạy em cách gấp quần áo gọn gàng và ngăn nắp.
Dòng sông uốn quanh làng như một dải lụa mềm mại.
Những ngôi sao lấp lánh như đang nháy mắt với em.
Em cùng bố trồng một cây hoa đào nhỏ trước sân.
Ngày khai giảng, sân trường rực rỡ cờ hoa.
Bạn Hùng luôn sẵn lòng giúp đỡ các bạn trong lớp.
Đàn trâu thong thả gặm cỏ bên bờ đê.
Chiếc lá bàng đỏ rực rơi xuống sân trường.
Chú bộ đội hải quân ngày đêm canh giữ biển đảo quê hương.
Bà ngoại em có mái tóc bạc trắng như cước.
Mùa đông, những cơn gió bấc thổi lạnh buốt.
Cây phượng vĩ trước cổng trường nở hoa đỏ rực.
Em thích nghe tiếng mưa rơi tí tách trên mái nhà.
Thầy hiệu trưởng khen lớp em có nhiều tiến bộ.
Bé Bi đang tập tô những nét chữ đầu tiên.
Những bông lúa chín vàng trĩu hạt trên cánh đồng.
Chúng em đi thăm viện bảo tàng lịch sử của tỉnh.
Chị Mai đọc truyện cổ tích cho em nghe trước giờ ngủ.
Chú gà trống gáy vang đánh thức cả xóm dậy.
Bố em là kĩ sư làm việc ở công trường xây dựng.
Con mèo nhà em rất thích nằm sưởi nắng bên thềm.
Hồ nước trong vắt phản chiếu bầu trời xanh ngắt.
Em luôn đội mũ bảo hiểm khi ngồi sau xe máy.
Bạn Lan được cô giáo chọn đi thi học sinh giỏi.
Gió thổi làm những ngọn tre đu đưa kẽo kẹt.
Mẹ đi chợ mua về một bó hoa cúc vàng tươi.
Ông mặt trời từ từ nhô lên sau dãy núi xa.
Lớp em quyên góp sách vở tặng các bạn vùng cao.
Những chú cá vàng bơi lội tung tăng trong bể kính.
Hôm nay, em được điểm mười môn Tiếng Việt.
Chú thợ điện trèo lên cột để sửa đường dây.
Bầy chim sẻ ríu rít chuyền cành trong vườn nhà bà.
Em giúp bà xâu kim để bà khâu áo.
Ánh trăng rằm tỏa sáng khắp sân nhà.
Ông em là một người lính đã từng ra trận.
Những hạt mưa xuân lất phất bay trên phố.
Cả nhà em quây quần bên mâm cơm tối ấm cúng.
Chú voi con dùng vòi phun nước tắm mát.
Bạn Minh cẩn thận bọc lại những quyển sách mới.""".split("\n")

LETTER_WORDS = {
    "đồ dùng học tập": "bút mực|hộp bút|com pa|giấy màu|bảng con|cục tẩy|bút sáp",
    "loài chim": "chim sẻ|chim én|chim sâu|chim gáy|bồ câu|chim công|đại bàng",
    "món ăn": "bánh chưng|phở bò|bún chả|xôi gấc|bánh mì|cơm tấm|nem rán",
    "cảm xúc": "vui sướng|hạnh phúc|lo lắng|bực bội|háo hức|ngạc nhiên|xấu hổ",
    "cây cối": "cây bàng|cây phượng|cây dừa|cây tre|cây xoài|cây cau|cây đa",
    "thiên nhiên": "cầu vồng|dòng suối|thác nước|ngọn núi|hòn đảo|bãi biển",
}

VERSES = """TH|Hạt mưa xuân lất phất, / Tưới mát những mầm non, / Cây vươn mình thức dậy, / Lộc biếc khắp đồi con.
TH|Em yêu dòng sông nhỏ, / Uốn khúc giữa làng quê, / Chiều chiều đàn trâu tắm, / Gió mát rượi bờ đê.
TH|Mặt trời lên đỏ ối, / Gà trống gáy vang trời, / Chim hót trên cành biếc, / Gọi bé dậy đi thôi.
TH|Chiếc lá bàng đỏ thắm, / Rơi xuống sân trường em, / Em nhặt về ép vở, / Giữ một mùa đông êm.
TH|Bà em ngồi bên bếp, / Thổi lửa nấu nồi khoai, / Khói bay lên nghi ngút, / Thơm cả một sớm mai.
TH|Thuyền ai trên sông vắng, / Chở đầy ánh trăng vàng, / Mái chèo khua nhè nhẹ, / Sóng vỗ nhịp rộn ràng.
TH|Bố em là bộ đội, / Canh giữ đảo xa xôi, / Em gửi thư ra đảo, / Nhớ bố lắm bố ơi.
TH|Ve kêu trên vòm lá, / Phượng nở đỏ sân trường, / Hè về rồi bạn nhé, / Nhớ nhau mãi còn thương.
TH|Đàn vịt con lạch bạch, / Theo mẹ xuống ao chơi, / Bơi tung tăng mặt nước, / Cạp cạp gọi nhau hoài.
TH|Sáng nay trời trong xanh, / Mây trắng bay lững lờ, / Em cùng bạn đến lớp, / Lòng vui như trong mơ.
TH|Con mèo mướp nhà em, / Hay nằm bên bếp lửa, / Đêm đêm đi rình chuột, / Giữ thóc lúa đầy bồ.
TH|Cô giáo em hiền lắm, / Giọng nói ngọt như đường, / Cô dạy em nét chữ, / Nét chữ thẳng như gương.
TH|Mùa thu trời xanh biếc, / Lá vàng rụng xôn xao, / Đêm rằm em rước đèn, / Cùng bạn hát ca dao.
CD|Lời nói chẳng mất tiền mua, / Lựa lời mà nói cho vừa lòng nhau.
CD|Dù ai nói ngả nói nghiêng, / Lòng ta vẫn vững như kiềng ba chân.
CD|Ai ơi giữ chí cho bền, / Dù ai xoay hướng đổi nền mặc ai.
CD|Cá không ăn muối cá ươn, / Con cãi cha mẹ trăm đường con hư.
CD|Mẹ già như chuối ba hương, / Như xôi nếp một, như đường mía lau.
CD|Thờ cha kính mẹ hết lòng, / Ấy là chữ hiếu dạy trong luân thường.
CD|Đi cho biết đó biết đây, / Ở nhà với mẹ biết ngày nào khôn.""".split("\n")

PARAGRAPHS = """Sáng thứ hai, trường em tổ chức lễ chào cờ.|Toàn trường xếp hàng ngay ngắn dưới sân.|Khi quốc ca vang lên, ai nấy đều nghiêm trang hướng về lá cờ.|Sau đó, thầy hiệu trưởng nhận xét tuần học vừa qua.|Lớp em được khen vì giữ vệ sinh sạch đẹp.
Chiều nay, em giúp bà làm bánh trôi.|Đầu tiên, bà nhào bột nếp với nước cho thật dẻo.|Tiếp theo, em ngắt bột thành từng viên nhỏ và cho đường vào giữa.|Bà thả những viên bánh vào nồi nước sôi.|Khi bánh nổi lên, bà vớt ra đĩa, cả nhà cùng thưởng thức.
Gần nhà em có một hồ sen rộng.|Mùa hè, sen nở hồng cả mặt hồ.|Lá sen xanh mướt, xòe ra như những chiếc ô.|Gió thổi qua, hương sen thơm ngát lan khắp xóm.|Em rất thích ra ngắm hồ sen vào mỗi buổi sáng.
Mỗi năm, quê em tổ chức hội đua thuyền.|Từ sáng sớm, người dân đã đứng kín hai bên bờ sông.|Tiếng trống thúc giục vang lên rộn rã.|Những chiếc thuyền lao vun vút trên mặt nước.|Đội thắng cuộc được mọi người reo hò chúc mừng.
Hôm qua, em bị sốt nên phải nghỉ học.|Mẹ đưa em đi khám bác sĩ.|Bác sĩ dặn em uống thuốc và nghỉ ngơi cho khỏe.|Buổi chiều, các bạn đến thăm và chép bài giúp em.|Em thấy thật vui vì có những người bạn tốt.
Chú chim sâu nhỏ bay đến vườn nhà em.|Chú nhảy nhót trên cành bưởi.|Cái mỏ nhỏ xíu của chú nhanh nhẹn bắt sâu trên lá.|Chẳng mấy chốc, cây bưởi đã sạch sâu.|Em thầm cảm ơn chú chim sâu chăm chỉ.
Tối thứ bảy, cả nhà em xem phim hoạt hình.|Mẹ làm bỏng ngô thơm phức.|Bố tắt bớt đèn cho giống rạp chiếu phim.|Em và em gái ngồi giữa, chăm chú theo dõi.|Bộ phim kết thúc, ai cũng khen hay.
Bé Na muốn tặng bà một món quà.|Na lấy giấy màu, bút sáp ra bàn.|Na vẽ một bó hoa thật to và tô màu rực rỡ.|Bên dưới, Na nắn nót viết lời chúc bà mạnh khỏe.|Nhận món quà, bà ôm Na vào lòng, cười rạng rỡ.
Trưa hè, trời nắng như đổ lửa.|Cây cối đứng im, không một ngọn gió.|Lũ gà rủ nhau vào bóng râm nằm nghỉ.|Chú chó Mực thè lưỡi nằm dưới gầm bàn.|Chỉ có tiếng ve vẫn kêu râm ran không ngớt.
Em có một con lợn đất màu hồng.|Mỗi khi được cho tiền, em lại bỏ vào lợn đất.|Cuối năm, con lợn đã nặng trĩu.|Em đập lợn và dùng số tiền ấy mua sách tặng bạn nghèo.|Mẹ khen em là đứa trẻ biết chia sẻ.
Buổi sáng, bến cảng thật nhộn nhịp.|Những con tàu lớn lần lượt cập bến.|Các chú công nhân bốc dỡ hàng hóa thoăn thoắt.|Tiếng còi tàu vang lên từng hồi.|Mặt trời lên cao, bến cảng càng thêm đông vui.
Chủ nhật, em cùng bố đi câu cá.|Hai bố con ngồi bên bờ ao từ sáng sớm.|Bố kiên nhẫn chỉ cho em cách móc mồi và thả câu.|Mãi đến trưa, em mới câu được một chú cá rô.|Em vui sướng mang cá về khoe với mẹ.
Trận mưa rào vừa tạnh.|Bầu trời được gột rửa sạch bong.|Lá cây xanh mướt, long lanh những giọt nước.|Lũ chim từ đâu bay về hót ríu rít.|Mọi vật như tươi tỉnh hẳn lên.
Mùa xuân, cây gạo đầu làng nở hoa.|Hoa gạo đỏ rực như những ngọn đuốc.|Đàn chim sáo kéo về ríu rít trên cành.|Cả làng như bừng sáng lên.
Bố mua cho em một chú cá vàng.|Em thả cá vào chiếc bể nhỏ.|Ngày nào em cũng cho cá ăn đúng giờ.|Chú cá lớn nhanh và bơi lội rất vui.""".split("\n")

STORIES = """Dê Đen và Dê Trắng cùng qua một chiếc cầu hẹp.|Hai chú không ai chịu nhường ai.|Chúng húc nhau ngay giữa cầu.|Cả hai cùng rơi tõm xuống dòng suối.|Từ đó, hai chú hiểu rằng phải biết nhường nhịn nhau.
Một con Cáo đói nhìn thấy chùm nho chín trên giàn cao.|Cáo nhảy lên nhiều lần nhưng không với tới.|Mệt quá, Cáo đành bỏ đi.|Vừa đi, Cáo vừa lẩm bẩm rằng nho còn xanh, chẳng ngon đâu.|Cáo tự an ủi mình để khỏi xấu hổ.
Một bác nông dân có con ngỗng ngày nào cũng đẻ một quả trứng vàng.|Bác muốn giàu thật nhanh nên mổ bụng ngỗng để lấy hết trứng.|Nhưng trong bụng ngỗng chẳng có quả trứng nào.|Con ngỗng chết, bác chẳng còn trứng vàng nữa.|Bác hối hận vì lòng tham của mình.
Thần Gió và Mặt Trời thi xem ai cởi được áo người đi đường.|Thần Gió thổi thật mạnh.|Người đi đường càng kéo chặt áo hơn.|Mặt Trời tỏa nắng ấm áp, người đi đường thấy nóng liền cởi áo ra.|Mặt Trời đã thắng nhờ sự ấm áp, nhẹ nhàng.
Hai chú gấu con nhặt được một chiếc bánh.|Hai chú cãi nhau vì ai cũng muốn phần to hơn.|Cáo đi qua liền xin chia giúp.|Cáo cắn bên này một miếng, bên kia một miếng, cuối cùng ăn gần hết bánh.|Hai chú gấu tiếc rẻ và hiểu ra không nên tranh giành nhau.
Nam rất hay nổi nóng với mọi người.|Bố đưa Nam một túi đinh và bảo mỗi lần nổi nóng hãy đóng một chiếc vào hàng rào.|Ngày đầu tiên, Nam đóng rất nhiều đinh.|Dần dần, Nam học được cách kiềm chế, số đinh ít đi.|Bố khen Nam và dặn con luôn biết giữ bình tĩnh.
Chú Ếch sống lâu ngày dưới đáy giếng.|Ếch tưởng bầu trời chỉ bé bằng cái vung.|Một năm trời mưa to, nước giếng dâng lên, Ếch nhảy ra ngoài.|Ếch vẫn nghênh ngang đi lại, chẳng thèm để ý xung quanh.|Ếch bị một con trâu đi qua giẫm bẹp.
Bé Lan được bà cho một hạt giống.|Lan gieo hạt vào chậu đất và tưới nước mỗi ngày.|Ít hôm sau, một mầm xanh nhỏ nhú lên.|Cây lớn dần và nở ra một bông hoa vàng rực.|Lan hái bông hoa đầu tiên tặng bà.
Trên đường đi học, Minh thấy một cụ già muốn qua đường.|Dòng xe cộ qua lại tấp nập, cụ đứng mãi không qua được.|Minh vội chạy lại, nắm tay dắt cụ sang đường.|Cụ già cảm ơn và khen Minh ngoan.|Minh đến lớp vừa kịp giờ, lòng vui phơi phới.
Đêm ấy, trời mất điện.|Cả nhà ngồi trong bóng tối, bé Bin sợ quá òa khóc.|Bố thắp một ngọn nến đặt giữa bàn.|Mẹ kể chuyện cổ tích, cả nhà cùng nghe.|Bin nín khóc và thấy đêm mất điện hóa ra cũng thật vui.""".split("\n")

CT_TRIPLES = """sáng|suốt;sung|túc;xuất|sắc
trầm|ngâm;chăm|chút;trong|veo
lóng|lánh;nô|nức;lạ|lùng
rì|rào;dìu|dắt;giản|đơn
ghi|chép;kĩ|càng;ngẫm|nghĩ
sửa|soạn;xao|xuyến;san|sẻ
chói|lọi;trìu|mến;chập|chờn
nồng|nàn;lấm|tấm;lơ|thơ
giòn|tan;dỗ|dành;rộn|rã
ngỡ|ngàng;nghiêng|ngả;nghỉ|ngơi""".split("\n")

DEFS = {
    ("en", "eng"): ["then|thanh gỗ hoặc sắt cài ngang để đóng chặt cửa",
                    "chén|bát nhỏ dùng để uống nước, uống trà",
                    "ven|phần đất sát bên bờ, bên cạnh, ví dụ: … sông, … đường",
                    "xén|cắt cho bằng, cho gọn, ví dụ: … tóc, … cỏ",
                    "nghẹn|bị tắc ở cổ khi nuốt"],
    ("an", "ang"): ["càng|bộ phận to khỏe ở đầu con cua, con dế",
                    "gan|chỉ người dũng cảm, không biết sợ hãi",
                    "tràn|nước dâng lên đầy quá và chảy ra ngoài",
                    "sàng|đồ đan bằng tre, mắt thưa, dùng để làm sạch gạo",
                    "lan|loài cây cảnh có hoa đẹp, thơm, thường treo ở hiên nhà"],
    ("s", "x"): ["sấm|tiếng nổ to, rền vang trên trời khi có mưa giông",
                 "xoài|loại quả có vỏ vàng, thịt vàng, vị ngọt thơm",
                 "sáo|loài chim lông đen, biết bắt chước tiếng người",
                 "xới|làm cho đất tơi xốp lên",
                 "sứa|con vật sống ở biển, thân mềm, trong suốt như thạch"],
    ("l", "n"): ["nương|ruộng trồng trên đất cao, đồi núi",
                 "lụa|vải dệt bằng tơ tằm, mềm và mịn",
                 "nấm|loại cây nhỏ hình như chiếc ô, mọc nơi ẩm ướt",
                 "lưới|đồ đan bằng sợi, mắt thưa, dùng để bắt cá",
                 "nụ|bông hoa lúc còn chúm chím, chưa nở"],
    ("ch", "tr"): ["trán|phần trên của khuôn mặt, từ lông mày đến chân tóc",
                   "chày|đồ dùng để giã, thường đi cùng cối",
                   "chuồng|nơi nhốt gia súc, gia cầm",
                   "trứng|vật do gà, vịt, chim đẻ ra, có vỏ cứng",
                   "chuông|vật bằng kim loại, gõ vào phát ra tiếng kêu vang"],
}

READING = """Chú Ong Vàng dậy từ rất sớm. Chú bay qua cánh đồng cải, đậu lên từng bông hoa để hút mật. Đến trưa, chú mang mật về tổ cho cả đàn.||Chú Ong Vàng bay qua cánh đồng gì?||Cánh đồng lúa;Cánh đồng cải;Cánh đồng ngô;Cánh đồng cỏ||1||Đoạn văn viết: chú bay qua cánh đồng cải.
Hôm nay, lớp 2A trồng cây ở góc vườn trường. Bạn Tuấn đào hố, bạn Hoa đặt cây, còn bạn Minh tưới nước. Cô giáo khen cả nhóm làm việc rất ăn ý.||Trong nhóm, bạn nào đặt cây xuống hố?||Bạn Tuấn;Bạn Minh;Bạn Hoa;Cô giáo||2||Bạn Hoa là người đặt cây.
Bà nội em có một mảnh vườn nhỏ sau nhà. Bà trồng rau muống, rau cải và mấy luống hành. Rau của bà xanh tốt quanh năm vì bà chăm tưới bón.||Vì sao rau của bà xanh tốt quanh năm?||Vì bà chăm tưới bón;Vì trời mưa nhiều;Vì mảnh vườn rất rộng;Vì bà mua giống rau đắt tiền||0||Đoạn văn viết: rau xanh tốt vì bà chăm tưới bón.
Mùa đông năm ấy rất lạnh. Bạn Hà thấy bác bảo vệ trường không có găng tay. Hà về nhờ mẹ dạy đan rồi tự tay đan tặng bác một đôi găng len.||Bạn Hà đã làm gì để giúp bác bảo vệ?||Mua tặng bác áo ấm;Đan tặng bác một đôi găng len;Mời bác vào lớp sưởi ấm;Nhờ mẹ đưa bác về nhà||1||Hà tự tay đan tặng bác một đôi găng len.
Đêm giao thừa, cả nhà em quây quần bên nồi bánh chưng. Đúng mười hai giờ, pháo hoa rực rỡ trên bầu trời. Bố mẹ chúc em một năm mới học giỏi, chăm ngoan.||Đoạn văn kể về thời điểm nào?||Đêm Trung thu;Đêm giao thừa;Ngày khai giảng;Ngày sinh nhật||1||Pháo hoa lúc mười hai giờ, bánh chưng, lời chúc năm mới: đó là đêm giao thừa.""".split("\n")

DIALOGUES = """Thấy Minh đứng một mình{,} Nam chạy lại hỏi{:}
- Sao cậu không vào chơi cùng các bạn{?}
Minh ngập ngừng{:}
- Tớ mới chuyển đến{,} chưa quen ai cả{.}
---
Mẹ hỏi Lan{:}
- Con đã làm xong bài tập chưa{?}
Lan đáp{:}
- Dạ{,} con xong rồi ạ{.}
---
Bé Na reo lên{:}
- Ôi{,} tuyết rơi kìa mẹ ơi{!}
Mẹ cười{:}
- Không phải tuyết đâu con{,} đó là hoa sưa rụng đấy{.}
---
Giờ Tiếng Việt{,} cô hỏi{:}
- Ai có thể đặt câu với từ chăm chỉ{?}
Hoa giơ tay{:}
- Thưa cô{,} bạn Lan rất chăm chỉ học bài ạ{.}
---
Ông hỏi cháu{:}
- Cháu có biết vì sao lá cây màu xanh không{?}
Bin lắc đầu{:}
- Cháu không biết ạ{.} Ông kể cho cháu nghe đi{!}
---
Thấy bạn làm rơi sách{,} Tú nhặt lên và nói{:}
- Sách của cậu đây{!}
Mai cảm động{:}
- Cảm ơn cậu nhiều nhé{!}
---
Trên đường về quê{,} Hưng hỏi bố{:}
- Bố ơi{,} còn bao lâu nữa thì đến nhà ông bà ạ{?}
Bố đáp{:}
- Khoảng nửa tiếng nữa thôi con{.}
---
Chị Hằng gọi em{:}
- Bống ơi{,} ra ăn cơm nào{!}
Bống nói vọng ra{:}
- Em ra ngay đây chị ơi{!}
---
Cô bán hàng hỏi{:}
- Cháu muốn mua gì nào{?}
Nga lễ phép{:}
- Cháu muốn mua một quyển vở và hai cái bút chì ạ{.}
---
Tan học{,} trời đổ mưa{.} Hà nói với bạn{:}
- Cậu đi chung ô với tớ nhé{!}
Huy mừng rỡ{:}
- Cảm ơn cậu{,} cậu tốt quá{!}""".split("\n---\n")

TYPED_PARAS = """Đây là bác Ba hàng xóm nhà em.[g] Bác là thợ sửa xe đạp.[g] Bác làm việc rất cẩn thận.[d] Ngày nào bác cũng sửa xe cho cả xóm.[h]
Chú Cuội là nhân vật trong truyện cổ tích.[g] Chú ngồi dưới gốc cây đa trên cung trăng.[h] Gương mặt chú buồn rười rượi.[d] Mỗi đêm rằm, trẻ em ngước nhìn chú Cuội.[h]
Bạn Ngọc là học sinh giỏi nhất lớp.[g] Ngọc có đôi mắt to, sáng long lanh.[d] Ngọc thường giảng bài cho các bạn.[h] Giọng Ngọc nhỏ nhẹ, dễ nghe.[d]
Đây là chiếc đèn ông sao em tự làm.[g] Đèn có năm cánh đỏ tươi.[d] Em dán giấy bóng kính quanh khung tre.[h] Tối Trung thu, em rước đèn khắp xóm.[h]
Hà Nội là thủ đô của nước ta.[g] Phố phường Hà Nội đông vui, nhộn nhịp.[d] Mùa thu, hoa sữa thơm nồng khắp phố.[d] Người dân dạo quanh hồ Gươm vào mỗi sáng.[h]
Con trâu là bạn của nhà nông.[g] Trâu có thân hình to khỏe.[d] Hằng ngày, trâu kéo cày ngoài đồng.[h] Đôi sừng trâu cong vút như lưỡi liềm.[d]
Cô Lan là bác sĩ ở bệnh viện huyện.[g] Cô rất hiền và tận tụy.[d] Cô khám bệnh cho các cụ già và em nhỏ.[h] Cô thường dặn mọi người giữ gìn sức khỏe.[h]
Đây là góc học tập của em.[g] Góc học tập nhỏ nhưng gọn gàng.[d] Em sắp xếp sách vở ngay ngắn trên giá.[h] Chiếc đèn bàn màu xanh rất xinh xắn.[d]
Chim công là loài chim rất đẹp.[g] Bộ lông đuôi của công rực rỡ sắc màu.[d] Công xòe đuôi múa trên bãi cỏ.[h] Mỗi lần công múa, mọi người đều trầm trồ.[h]
Bác Tư là người đưa thư của xóm em.[g] Bác đạp xe đi khắp các ngõ.[h] Nụ cười của bác hiền hậu.[d] Bác trao thư tận tay từng nhà.[h]""".split("\n")

COUNT_SENT = """Bé Lan [h:quét] sân và [h:tưới] hoa.
Bầu trời mùa thu [d:trong] và [d:cao].
Mẹ [h:mua] cho em một chiếc áo [d:mới] rất [d:đẹp].
Ông [h:đọc] báo, bà [h:nhặt] rau, còn em [h:học] bài.
Quả cam [d:to], [d:tròn] và [d:mọng] nước.
Bạn Nam [d:cao] và [d:khỏe] nhất lớp.
Các bạn [h:hát] và [h:vỗ] tay rất [d:vui].
Chú chó [h:chạy] ra cổng và [h:vẫy] đuôi mừng em.
Dòng sông [d:trong] [d:xanh] [h:chảy] qua làng.
Bố [h:lau] chiếc xe máy [d:cũ] cho [d:sạch].
Chị Mai [h:cắt] giấy và [h:dán] những bông hoa [d:xinh].
Em [h:rửa] bát và [h:lau] bàn giúp mẹ.
Bạn Hoa [d:hiền] và [d:dịu dàng].
Những bông hoa [d:đỏ] [h:nở] trong vườn.
Chú thỏ [d:trắng] [h:nhảy] qua bụi cỏ [d:xanh].""".split("\n")

KNOW = """Cơ quan nào giúp chúng ta thở?|Cơ quan hô hấp|Cơ quan tiêu hóa;Cơ quan vận động;Cơ quan bài tiết|Mũi, khí quản, phổi thuộc cơ quan hô hấp, giúp chúng ta thở.
Bộ phận nào dưới đây thuộc cơ quan tiêu hóa?|Dạ dày|Phổi;Tim;Xương|Miệng, thực quản, dạ dày, ruột thuộc cơ quan tiêu hóa.
Bộ phận nào bơm máu đi khắp cơ thể?|Tim|Phổi;Dạ dày;Ruột|Tim co bóp, bơm máu đi nuôi khắp cơ thể.
Xương và cơ thuộc cơ quan nào?|Cơ quan vận động|Cơ quan hô hấp;Cơ quan tiêu hóa;Cơ quan bài tiết|Xương và cơ giúp cơ thể cử động, gọi là cơ quan vận động.
Để có cơ thể khỏe mạnh, em cần ăn uống thế nào?|Ăn đủ chất, uống đủ nước|Chỉ ăn bánh kẹo;Bỏ bữa sáng;Uống thật nhiều nước ngọt|Ăn đủ chất, đủ bữa, uống đủ nước giúp cơ thể khỏe mạnh.
Biển báo giao thông hình tròn, viền đỏ thường là loại biển gì?|Biển báo cấm|Biển chỉ dẫn;Biển báo nguy hiểm;Biển hiệu lệnh|Biển báo cấm thường có hình tròn, viền đỏ.
Biển báo hình tam giác, viền đỏ, nền vàng là loại biển gì?|Biển báo nguy hiểm|Biển báo cấm;Biển chỉ dẫn;Biển hiệu lệnh|Biển báo nguy hiểm có hình tam giác, viền đỏ, nền vàng.
Khi qua đường ở nơi có vạch kẻ trắng, em cần làm gì?|Quan sát kĩ và đi trên vạch kẻ dành cho người đi bộ|Chạy thật nhanh qua đường;Vừa đi vừa chơi đùa;Đi chéo qua giữa ngã tư|Đi trên vạch kẻ đường dành cho người đi bộ và quan sát xe cộ.
Con vật nào dưới đây là động vật hoang dã sống trong rừng?|Con hươu|Con trâu;Con gà;Con lợn|Hươu là động vật hoang dã sống trong rừng; trâu, gà, lợn là vật nuôi.
Con vật nào vừa sống được dưới nước vừa sống được trên cạn?|Con ếch|Con cá chép;Con mèo;Con chim sẻ|Ếch có thể sống cả dưới nước và trên cạn.
Cây nào dưới đây sống dưới nước?|Cây súng|Cây xương rồng;Cây thông;Cây bàng|Cây súng, cây sen, cây bèo là những cây sống dưới nước.
Cây xương rồng thường sống ở nơi nào?|Nơi khô hạn, nhiều cát|Dưới đáy hồ;Trong đầm lầy;Dưới biển sâu|Xương rồng chịu được khô hạn nên sống được ở nơi nhiều cát.
Thân cây có nhiệm vụ gì?|Nâng đỡ cây và vận chuyển chất nuôi cây|Hút nước từ đất;Tạo ra hạt giống;Làm cho hoa có mùi thơm|Thân cây nâng đỡ tán lá và vận chuyển nước, chất dinh dưỡng đi nuôi cây.
Ở nước ta, vùng nào có nhiều núi cao và ruộng bậc thang?|Vùng núi phía Bắc|Đồng bằng sông Cửu Long;Các thành phố lớn;Các hòn đảo ngoài biển|Vùng núi phía Bắc có nhiều núi cao và ruộng bậc thang.
Đồng bằng nào lớn nhất nước ta?|Đồng bằng sông Cửu Long|Đồng bằng sông Hồng;Đồng bằng ven biển miền Trung;Cao nguyên Mộc Châu|Đồng bằng sông Cửu Long là đồng bằng lớn nhất Việt Nam.
Đỉnh núi cao nhất Việt Nam có tên là gì?|Phan-xi-păng|Núi Bà Đen;Núi Ngọc Linh;Núi Tam Đảo|Phan-xi-păng ở dãy Hoàng Liên Sơn là đỉnh núi cao nhất Việt Nam.
Sông nào chảy qua thủ đô Hà Nội?|Sông Hồng|Sông Hương;Sông Hàn;Sông Sài Gòn|Sông Hồng chảy qua thủ đô Hà Nội.
Sông Hương chảy qua thành phố nào?|Huế|Hà Nội;Đà Nẵng;Hải Phòng|Sông Hương chảy qua thành phố Huế.
Bác Hồ sinh vào ngày nào?|Ngày 19 tháng 5|Ngày 2 tháng 9;Ngày 1 tháng 6;Ngày 20 tháng 11|Bác Hồ sinh ngày 19 tháng 5 năm 1890.
Quê hương của Bác Hồ ở tỉnh nào?|Nghệ An|Hà Tĩnh;Thanh Hóa;Quảng Ninh|Bác Hồ quê ở làng Sen, tỉnh Nghệ An.
Quốc ca Việt Nam là bài hát nào?|Tiến quân ca|Như có Bác trong ngày vui đại thắng;Cả nhà thương nhau;Em yêu trường em|Quốc ca Việt Nam là bài Tiến quân ca của nhạc sĩ Văn Cao.
Khi chào cờ, em cần đứng như thế nào?|Đứng nghiêm, mắt hướng về lá cờ|Ngồi xuống đất;Quay sang nói chuyện với bạn;Quay lưng lại lá cờ|Khi chào cờ phải đứng nghiêm trang, hướng về Quốc kì.
Khi thấy bạn bị bắt nạt, em nên làm gì?|Báo ngay cho thầy cô hoặc người lớn|Đứng xem cho vui;Bỏ đi chỗ khác;Cùng trêu bạn|Cần báo ngay cho người lớn để giúp bạn.
Khi có người lạ cho quà và rủ đi chơi, em nên làm gì?|Từ chối và báo cho bố mẹ, thầy cô|Nhận quà và đi theo;Đi theo nhưng không nhận quà;Giấu không nói với ai|Không đi theo người lạ, phải báo ngay cho người lớn.
Để tiết kiệm nước, em cần làm gì?|Khóa vòi nước sau khi dùng|Để vòi nước chảy suốt;Dùng nước tạt nhau chơi;Xả nước khi không dùng|Khóa vòi khi không dùng để tiết kiệm nước.
Việc làm nào giúp tiết kiệm điện?|Tắt đèn, quạt khi ra khỏi phòng|Bật ti vi suốt đêm;Mở tủ lạnh liên tục;Bật đèn cả ban ngày|Tắt các đồ dùng điện khi không dùng để tiết kiệm điện.
Loại rác nào dưới đây có thể tái chế?|Chai nhựa, giấy báo cũ|Vỏ trái cây;Thức ăn thừa;Lá cây khô|Chai nhựa, giấy, lon kim loại có thể tái chế.
Ngày Phụ nữ Việt Nam là ngày nào?|Ngày 20 tháng 10|Ngày 8 tháng 3;Ngày 1 tháng 6;Ngày 2 tháng 9|Ngày 20 tháng 10 là Ngày Phụ nữ Việt Nam; ngày 8 tháng 3 là Ngày Quốc tế Phụ nữ.
Giỗ Tổ Hùng Vương vào ngày nào âm lịch?|Ngày 10 tháng 3|Ngày 15 tháng 8;Ngày 1 tháng 1;Ngày 5 tháng 5|Giỗ Tổ Hùng Vương là ngày mùng 10 tháng 3 âm lịch.
Đền Hùng nằm ở tỉnh nào?|Phú Thọ|Ninh Bình;Bắc Ninh;Thái Nguyên|Đền Hùng ở tỉnh Phú Thọ.""".split("\n")

AD_SENT = """Mẹ {ch}ọn cho em chiếc áo {tr}ắng tinh.
{Tr}ên cành cây, {ch}ú {ch}im non đang {ch}ờ mẹ.
Bà {tr}ồng {ch}uối và {tr}ầu không ở góc vườn.
Lớp em {tr}ang {tr}í góc học tập thật đẹp.
Mùa {x}uân, {s}ân trường rộn rã tiếng {s}áo.
Chiếc {x}e buýt màu {x}anh vừa đỗ ở bến.
Bà {s}ai em {x}uống bếp lấy đĩa {x}ôi.
Những ngôi {s}ao {x}a {x}ăm lấp lánh trên bầu trời.
{Gi}ữa trưa hè, tiếng ve {r}ộn {r}ã khắp nơi.
Mẹ {d}ặn em {gi}ữ {gi}ày {d}ép sạch sẽ.
Ông {r}ót trà {r}ồi {d}ạy em chơi cờ.
Những {gi}ọt nước {r}ơi xuống mặt hồ {d}ịu êm.
{N}ắng {l}ên, {l}àn sương mỏng tan dần.
Bé {N}a {n}âng niu chú mèo {n}on.
Đàn {l}ợn con {n}ằm im trong chuồng {l}ót rơm.
Ông {n}ội kể chuyện {l}àng quê thời {n}iên thiếu.
Chú {k}iến {c}õng hạt gạo về tổ.
{Ngh}e tiếng {g}à gáy, em {ng}ồi dậy.
Em {gh}i lại những điều cô {k}ể.
Bé {ngh}iêng đầu nhìn chiếc {k}éo.""".split("\n")

KNOW += """Loài vật nào dưới đây đẻ con và nuôi con bằng sữa?|Con mèo|Con gà;Con vịt;Con cá|Mèo đẻ con và nuôi con bằng sữa; gà, vịt, cá đẻ trứng.
Lá cây thường có màu gì?|Màu xanh lục|Màu đen;Màu tím;Màu trắng|Phần lớn lá cây có màu xanh lục.
Trong một ngày, Mặt Trời ở trên cao nhất vào lúc nào?|Buổi trưa|Buổi sáng sớm;Buổi chiều tối;Nửa đêm|Buổi trưa, Mặt Trời ở trên cao nhất, trời nắng nhất.""".split("\n")
