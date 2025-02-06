---
permalink: /
title: "Yunfan Lu's Academic Homepage"
excerpt: ""
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

I am Yunfan Lu, a final-year Ph.D. student at HKUST (gz), supervised by [Prof. Hui Xiong](https://scholar.google.com/citations?user=cVDF1tkAAAAJ&hl=en), and collaborating closely with [Prof. Yusheng Wang](https://ywang-robot.com/) at the University of Tokyo.
My research centers on **event-based vision and computational imaging**, with a focus on challenges, *e.g.,* HDR, low-light enhancement, deblurring, frame interpolation, rolling shutter correction, and super-resolution.
<span style="color: #CC0000; font-style: italic;">
My long-term objective is to develop imaging systems for robots that emulate the agility of biological vision by designing an integrated approach that includes optical structures, sensor technology, and advanced imaging algorithms.</span>

I earned my master's degree from the University of Chinese Academy of Sciences under the supervision of [Prof. Jun Xiao](https://people.ucas.ac.cn/~xiaojun), where I received the China National Scholarship (top 0.8%). I was also a visiting student at INRIA, Paris. During my bachelor's at NUST, I was awarded a [Silver Medal](http://acm.pku.edu.cn/icpc_pku2017/2017awardlist.html) in the ACM/ICPC Asia Regional Contest.
In industry, I gained experience at DJI under [Dr. Menglong Zhu](https://scholar.google.com/citations?user=y3xgouMAAAAJ) and at HONOR, working with Dr. Ye Gao, focusing on computational photography for mobile devices. My passion for imaging technology has driven my work across both academia and industry.

<span style="color: #CC0000;">
As I enter my final Ph.D. year in 2025, I seek visiting student opportunities and plan to pursue a postdoc in 2026.



# 🔥 News
- *2025.01*: &nbsp;🎉🎉 One paper accepted at ICLR 2025!
- *2024.06*: &nbsp;📰 I was interviewed by **China Daily** about computational imaging with event cameras. [Read the article](https://www.chinadaily.com.cn/a/202406/19/WS6671e8b8a31095c51c50993c.html)
- *2024*: &nbsp;🎉🎉 Two papers published at **ECCV 2024**!
- *2024*: &nbsp;🎉🎉 Two papers published at **CVPR 2024**, including one <span style="color: red;"> **Oral** 🎤</span>!
- *2023*: &nbsp;🎉🎉 One Paper published at **CVPR 2023**!
- *2022*: &nbsp;🎉🎉 One Paper published at **ECCV 2022**!


# 🌟 Public Service
- I have served as a reviewer for **TPAMI, IJCV, TMM, CVPR, ICCV, ECCV, NIPS, ICLR,** and **ICASSP**.


# 📝 Publications

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/0-iclr25-rgbe-isp.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## RGB-Event ISP: The Dataset and Benchmark
**Yunfan LU**, Yanlin Qian, Ziyang Rao, Junren Xiao, Liming Chen, Hui Xiong

*The first dataset and benchmark for event-guided ISP, leveraging event-RAW paired data to enhance the ISP pipeline.*

**Key Words:** Event Camera, Image Signal Processor, Color Correction, Denoising

[**📄 Paper**](https://arxiv.org/abs/2501.19129), [**💻 Code**](https://github.com/yunfanLu/RGB-Event-ISP) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/RGB-Event-ISP?style=social)](https://github.com/yunfanLu/RGB-Event-ISP)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/0-eccv24-uniinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## UniINR: Unifying Spatial-Temporal INR for RS Video Correction, Deblur, and Interpolation with an Event Camera
**Yunfan LU**, Guoqiang Liang, Yusheng Wang, Lin Wang, Hui Xiong

*The first approach to recover arbitrary frame-rate sharp global shutter frames from rolling shutter blur frames and paired events.*

**Key Words:** Rolling Shutter Correction, Deblurring, Frame Interpolation

[**📄 Paper**](https://arxiv.org/pdf/2305.15078), [**💻 Code**](https://github.com/yunfanLu/UniINR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/UniINR?style=social)](https://github.com/yunfanLu/UniINR), [**🎥 Video**](https://youtu.be/Zfx9jBkSZmg)
<!-- <strong><span class='show_paper_citations' data='DhtAFkwAAAAJ:ALROH1vI_8AC'></span></strong> -->
</div>
</div>



<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/1-eccv24-inr-event.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Revisit Event Generation Model: Self-Supervised Learning of Event-to-Video Reconstruction with Implicit Neural Representations
Zipeng Wang, **Yunfan LU**, Lin Wang

*The first self-supervised approach to reconstruct high temporal resolution intensity frames from event data without training dataset.*

**Key Words:** Implicit Neural Representations, Model-based Event-to-Video Reconstruction

[**📄 Paper**](https://arxiv.org/pdf/2407.18500), [**💻 Code**](https://github.com/wzpscott/EvINR)[![GitHub stars](https://img.shields.io/github/stars/wzpscott/EvINR?style=social)](https://github.com/wzpscott/EvINR)

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2024 (Oral)</div><img src='images/4-cvpr24-lowlight.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Towards Robust Event-guided Low-Light Image Enhancement: A Large-Scale Real-World Event-Image Dataset and Novel Approach <span style="color: red;"> Oral 🎤</span>
Guoqiang Liang, Kanghao Chen, Hangyu Li, **Yunfan LU**, Lin Wang

*EvLight is a novel event-guided low-light image enhancement approach leveraging a new large-scale real-world event-image dataset, achieving superior performance through multi-scale fusion and SNR-guided feature selection.*

**Key Words:** Low-light Enhancement, Real-world dataset

[**📄 Paper**](https://arxiv.org/pdf/2404.00834), [**💻 Code**](https://github.com/EthanLiang99/EvLight) [![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
, **💾 Dataset** [Baidu Pan](https://pan.baidu.com/s/1ad56IgSmCwDhorhwAwFlog?pwd=w7qe),[OneDrive](https://hkustgz-my.sharepoint.com/:f:/g/personal/gliang041_connect_hkust-gz_edu_cn/Ep_8Acz6cd1GjwtmEjAG0w8BkQsBWDjyHf9_56XSLTNLSw)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR W 2024</div><img src='images/3-cvpr24-demosaic.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Event Camera Demosaicing via Swin Transformer and Pixel-focus Loss
**Yunfan LU**, Yijie Xu, Wenzong MA, Weiyu Guo, Hui Xiong

*A Swin-Transformer-based model is proposed to tackle **MIPI-2024 demosaicing challenges** ([Link](https://arxiv.org/pdf/2405.04867)) in the RAW domain of event cameras.*

**Key Words:** Event Camera Demosaicing, RAW domain

[**📄 Paper**](https://arxiv.org/pdf/2404.02731), [**📄 MIPI-2024 Workshop Report**](https://arxiv.org/pdf/2405.04867)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2023</div><img src='images/5-cvpr23-egvsr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Learning Spatial-Temporal Implicit Neural Representations for Event-Guided Video Super-Resolution
**Yunfan Lu**, Zipeng Wang, Minjie Liu, Hongjian Wang, Lin Wang

*This paper presents a novel framework for video super-resolution (VSR) at arbitrary scales using event cameras, leveraging implicit neural representations and spatial-temporal interpolation to achieve superior performance over prior methods.*

**Key Words:** Video Super-Resolution, Implicit Neural Representations

[**📄 Paper**](https://arxiv.org/pdf/2303.13767), [**💻 Code**](https://github.com/yunfanLu/INR-Event-VSR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/INR-Event-VSR?style=social)](https://github.com/yunfanLu/INR-Event-VSR)
, [**💾 Dataset**](https://pan.baidu.com/s/1_J9rNdhEjEsMSLrv5biflg) `pw: cvpr`, [**🎥 Video**](https://youtu.be/ty531p2Me7Q?si=vFSSi1L8ayyIielv)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2022</div><img src='images/6-eccv22-mmp.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Efficient video deblurring guided by motion magnitude
Yusheng Wang, **Yunfan Lu**, Ye Gao, Lin Wang, Zhihang Zhong, Yinqiang Zheng, Atsushi Yamashita

*Deblurring framework that uses motion magnitude prior to guide efficient video deblurring via pixel-wise blur detection and integration into a recurrent neural network.*

**Key Words:** Video Deblurring, Motion Magnitude Prior

[**📄 Paper**](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136790403.pdf),
[**💻 Code**](https://github.com/sollynoay/MMP-RNN) [![GitHub stars](https://img.shields.io/github/stars/sollynoay/MMP-RNN?style=social)](https://github.com/sollynoay/MMP-RNN)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Sensor 2021</div><img src='images/7-change.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Three-Dimensional Model of the Moon with Semantic Information of Craters Based on Chang’e Data
Yunfan Lu, Yifan Hu, Jun Xiao, Lupeng Liu, Long Zhang, Ying Wang

*This paper proposes a framework to create a 3D model of the Moon with crater information using Chang'E data.*

**Key Words:** Chang E Dataset, 3D model of the Moon, Crater Information

[**📄 Paper**](https://www.mdpi.com/1424-8220/21/3/959)
</div>
</div>


<!--  -->
# 📑 Underviewed Papers

<!-- Under View -->
<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/8-hrinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## HR-INR: Continuous Space-Time Video Super-Resolution via Event Camera
**Yunfan Lu**, Zipeng Wang, Yusheng Wang, Hui Xiong

*HR-INR, a novel C-STVSR framework utilizing event cameras and implicit neural representation to effectively capture holistic dependencies and regional nonlinear motions for video super-resolution, achieving superior performance across multiple datasets.*

**Key Words:** Continuous Space-time Video Super-resolution, Event Temporal Pyramid Representation

[**📄 Paper**](https://www.mdpi.com/1424-8220/21/3/959),
[**💻 Code**](https://github.com/yunfanLu/HR-INR)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/14-evlight++.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Low-Light Video Enhancement with an Event Camera: A Large-Scale Real-World Dataset, Novel Method, and More
Kanghao Chen, Guoqiang Liang, Hangyu Li, **Yunfan Lu**, Lin Wang

*EvLight++ is an event-guided low-light video enhancement method using a large-scale event-video dataset, significantly improving enhancement quality and performance in semantic segmentation and depth estimation.*

**Key Words:** Low-light Video Enhancement, Large-scale Dataset

[**📄 Paper**](https://arxiv.org/pdf/2408.16254),
[**💻 Code**](https://github.com/EthanLiang99/EvLight)
[![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/11-egrsvfi.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Self-supervised Learning of Event-guided Video Frame Interpolation for Rolling Shutter Frames
Yunfan Lu, Guoqiang Liang, Lin Wang

*A self-supervised framework for recovering arbitrary frame rate global shutter frames from rolling shutter frames using event camera guidance, leveraging displacement field estimation to correct distortion and achieve video frame interpolation.*

**Key Words:** Rolling Shutter Correction, Event-guided Video Frame Interpolation

[**📄 Paper**](https://arxiv.org/pdf/2306.15507)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/10-prior-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Priors in Deep Image Restoration and Enhancement: A Survey
Yunfan Lu, Yiqi Lin, Hao Wu, Yunhao Luo, Xu Zheng, Hui Xiong, Lin Wang

*Comprehensive survey on the role of priors in deep learning-based image restoration and enhancement, offering a theoretical analysis, taxonomy, discussion of applications, and future research directions..*

**Key Words:** Survey, Image Restoration and Enhancement, Priors Analysis

[**📄 Paper**](https://arxiv.org/pdf/2302.08890),
[**📝 Page**](https://github.com/yunfanLu/Awesome-Image-Prior)
[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Awesome-Image-Prior?style=social)](https://github.com/yunfanLu/Awesome-Image-Prior)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/9-ev-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Deep learning for event-based vision: A comprehensive survey and benchmarks
Xu Zheng, Yexin Liu, **Yunfan Lu**, Tongyan Hua, Tianbo Pan, Weiming Zhang, Dacheng Tao, Lin Wang

*This paper presents a comprehensive survey of deep learning (DL) techniques for event-based vision, categorizing methods, benchmarking experiments, and discussing future challenges and opportunities in this emerging field..*

**Key Words:** Survey, Event Cameras, Deep Learning, Vision and Robotics

[**📄 Paper**](https://arxiv.org/pdf/2302.08890), [**📝 Page**](https://github.com/yunfanLu/Awesome-Events-Deep-Learning)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Awesome-Events-Deep-Learning?style=social)](https://github.com/yunfanLu/Awesome-Events-Deep-Learning)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/12-vmeta-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Vetaverse: Technologies, applications, and visions toward the intersection of metaverse, vehicles, and transportation systems
Pengyuan Zhou, Jinjing Zhu, Yiting Wang, **Yunfan Lu**, Zixiang Wei, Haolin Shi, Yuchen Ding, Yu Gao, Qinglong Huang, Yan Shi, Ahmad Alhilal, Lik-Hang Lee, Tristan Braud, Pan Hui

*Vetaverse, a concept blending the vehicular industry and Metaverse into a continuum, providing large-scale transportation system management (TS-Metaverse) and personalized immersive infotainment (IV-Metaverse), while discussing enabling technologies, challenges, and future research directions..*

**Key Words:** Vehicular-Metaverse, Intelligent Transportation Systems, Immersive infotainment

[**📄 Paper**](https://arxiv.org/pdf/2210.15109)
</div>
</div>



# 🎖 Honors and Awards
- 2019 Scholarship of Summer School by INRIA and Institut Français.
- 2018 China National Scholarship. (Top 0.8%).
- 2017 Silver Medal, The ACM-ICPC Asia Regional Contest 2017 Beijing Site (rank: 34/168).
- 2017 Bronze Medal, The CCF-CCPC China Contest 2017 Qianhuangdao Site (rank: 51/276).

# 💻 Work Experience
- 2023.09 - 2024.12, HKUST (gz), Teaching Assistant for courses [Data Mining (taught by Prof. Xiong)](https://www.hkust-gz.edu.cn/people/hui-xiong/) and [Autonomous AI (taught by Prof. Junwei Liang)](https://junweiliang.me/teaching.html#teaching).
- 2021.04 - 2022.01, HONOR, Senior Algorithm Engineer in Beijing, China, Sensor and Algorithm Solutions Department, led by Dr. Ye Gao.
- 2020.07 - 2021.04, DJI, Algorithm Engineer in Shenzhen, China, Machine Learning Department, led by Dr. Menglong Zhu.
- 2019.05 - 2020.02, Tencent, Multimedia Laboratory, Research Intern in Beijing, China, led by Dr. Shan Liu.

<div id="clustrmap-container" style="width: 400px; height: 400px; display: flex; justify-content: center; align-items: center; overflow: hidden; position: relative; margin: 0 auto;">
  <script type="text/javascript" id="clstr_globe" src="//clustrmaps.com/globe.js?d=VbX3oPL9Em_6AJ0mfq2WBPf4-08G4ZPapaz7QR7iwaM"></script>
</div>
