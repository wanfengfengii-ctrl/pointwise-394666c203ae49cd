# 曝光片复核台

一件试样在写台产生一张片。写台用 Writer.write(points, layer) 办理，返回 Mount。Layer(fixed) 的入参是本片制造时的固定格 (格号, 亮暗) 序列，暗为 0，亮为 1。Mount.transport() 返回八字节小端实物格图，整数位 i 为格 i，最高位恒零。承载物只有这 63 个格。传输载体中的空余位不能带信息。

ScanHead.scan(carrier) 从实物重新生成十五字节扫描帧。头三个字节为十六进制 50 46 3F，随后八字节依格号升序、高位在先，最后一位补零。末四字节是前十一字节的 zlib.crc32，小端序。扫描头不接收写入委托或写台回执。

Reader.feed(fragment) 接受 bytes 并返回 None。Reader.end() 表示外部件末，返回一张 Receipt，再次调用从新的空件起算。成功时 status 为 OK，points 为七个整数的元组，total 为整数和。退件时 status 为 BAD_FRAME，points 为空元组，total 为 None。

可用独立进程接线。python3 -m exposure.dispatch 从标准输入读取一份含 points 和 fixed 的 JSON 对象，向标准输出写八字节载体。python3 -m exposure.scanhead 从标准输入收取该载体，输出扫描帧。python3 -m exposure.review 逐行读取 JSON，十六进制字符串是一段实收字节，null 是外部件末，每到件末输出一行回执。

从根目录运行 python3 -m exposure.demo 可观察坏校验件、对照片和固定亮格片在同一读台的回执。python3 incident.py 对照两张原数不同的片。python3 -B -m unittest -v test_exposure 运行全套业务回归。.pointwise-runtime.json 保存核验与演示入口。
