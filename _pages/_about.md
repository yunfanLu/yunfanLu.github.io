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

Yunfan Lu is a final-year Ph.D. student at HKUST (GZ) advised by [Prof. Hui Xiong](https://scholar.google.com/citations?user=cVDF1tkAAAAJ&hl=en) (Fellow of AAAS, AAAI and IEEE).
He has also worked with the Robotics and Perception Group, hosted by [Prof. Davide Scaramuzza](https://rpg.ifi.uzh.ch/people_scaramuzza.html).
He collaborates with [Prof. Yusheng Wang](https://ywang-robot.com/) (UTokyo), [Dr. Xiaogang Xu](https://xuxiaogang.com/) (CUHK), and [Dr. Yanlin Qian](https://scholar.google.co.uk/citations?user=EMnEhLIAAAAJ&hl=en) (DJI/Hasselblad).
He received his master’s degree from UCAS supervised by Prof. Jun Xiao, and his bachelor’s degree from NUST.
<span style="color: #993388; font-style: italic;">His long-term goal is to build imaging systems that approach the agility of biological vision.</span>

Feel free to reach out. Email: `ylu066@connect.hkust-gz.edu.cn`, WeChat: `for0toinf`.


# 🔥 News
- *2026.06*: &nbsp;🎉🎉 One paper accepted at **ECCV 2026**, HESIM!
- *2026.04*: &nbsp;🎉🎉 Our workshop "[Event-Based Multimodal Vision](https://eventbasemultimodalvision.github.io/)" has been accepted by ECCV 2026. Stay tuned!
- *2026.03*: &nbsp;🎉🎉 One paper accepted at **IEEE TMM**, DeblurSplat!
- *2026.02*: &nbsp;🎉🎉 One paper accepted at **CVPR 2026**, [EvDehaze](https://evdehaze.github.io/)!
- *2025.11*: &nbsp;🎉🎉 Two papers accepted: one at **AAAI 2025** and one at **IEEE T-AI**.!
- *2025.10*: &nbsp;🎉🎉 Two paper accepted at **IJCV**!
- *2025.09*: &nbsp;🎉🎉 One paper accepted at **IEEE TPAMI**!
- *2025.05*: &nbsp;🎉🎉 One paper accepted at **IEEE TVCG**!
- *2025.03*: &nbsp;🎉🎉 One paper accepted at **CVPR 2025**!
- *2025.01*: &nbsp;🎉🎉 One paper accepted at **ICLR 2025**!
- *2024.06*: &nbsp;📰 I was interviewed by **China Daily** about computational imaging with event cameras. [Read the article](https://www.chinadaily.com.cn/a/202406/19/WS6671e8b8a31095c51c50993c.html)
- *2024*: &nbsp;🎉🎉 Two papers published at **ECCV 2024**!
- *2024*: &nbsp;🎉🎉 Two papers published at **CVPR 2024**, including one <span style="color: red;"> **Oral** 🎤</span>!
- *2023*: &nbsp;🎉🎉 One Paper published at **CVPR 2023**!
- *2022*: &nbsp;🎉🎉 One Paper published at **ECCV 2022**!


# 🌟 Public Service
- I have served as a reviewer for **TPAMI, TOG, TRO, IJCV, TIP, TMM, CVPR, ICCV, ECCV, NIPS, ICLR, ICML, AAAI, IJCAI, ACM-MM, ICASSP**.
  - Awarded the 2025, 2024 Reviewer Certificate by Prof. Kyoung Mu Lee, the Editor-in-Chief  of IEEE TPAMI, for peer review contributions.


# 📝 Publications

<div class="publication-grid">

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2026</div><img src='images/hesim/2-APS-Noise-Calibration-Pixel-Circuit.jpg' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Hybrid Event–Frame Sensors: Modeling, Calibration, and Simulation
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu </span>,
Nico Messikommer, Xiaogang Xu, Liming Chen, Yuhan Chen, Nikola Zubic, Davide Scaramuzza, Hui Xiong

**Key Words:** Hybrid Sensor, Event Camera

[**💻 Page**](https://yunfanlu.github.io/HESIM/), [**📄 Paper**](https://arxiv.org/pdf/2511.18037)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2026</div><img src='images/2603-CVPR-EvDehaze.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## From Events to Clarity: The Event-Guided Diffusion Framework for Dehazing
Ling Wang\*,  <span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu * </span>, Wenzong Ma, Huizai Yao, Pengteng Li, Hui Xiong† 
(\*Equal contribution)

**Key Words:** Diffusion Framework , Event Camera

[**💻 Page**](https://evdehaze.github.io/), [**📄 Paper**](https://arxiv.org/pdf/2511.11944v1)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE-TMM</div><img src='images/2603-TMM-GS.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## DeblurSplat: Traditional SfM-free 3D Gaussian Splatting with EventCamera for Robust Deblurring
Pengteng Li, Pinhao Song, Weiyu Guo, Huizai Yao, <span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu † </span>, F. Richard Yu, Hui Xiong † 
*(† Corresponding author)*

**Key Words:** 3D GS, Event Camera

[**📄 Paper**](https://arxiv.org/abs/2509.18898)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IJCV</div><img src='images/8-hrinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## HR-INR: Continuous Space-Time Video Super-Resolution via Event Camera
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Zipeng Wang, Yusheng Wang, Hui Xiong

**Key Words:** Continuous Space-time Video Super-resolution, Event Temporal Pyramid Representation

[**📄 Paper**](https://arxiv.org/pdf/2405.13389),
[**💻 Code**](https://github.com/yunfanLu/HR-INR)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/HR-INR?style=social)](https://github.com/yunfanLu/HR-INR)
</div>
</div>

<!-- Under View -->
<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IJCV</div><img src='images/2502-see.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## SEE: See Everything Every Time - Adaptive Brightness Adjustment for Broad Light Range Images via Events
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Xiaogang Xu, Hao Lu, Yanlin Qian, Pengteng Li, Huizai Yao, Bin Yang, Junyi Li, Qianyi Cai, Weiyu Guo, Hui Xiong

**Key Words:** Brightness Adjustment, Event-based Imaging, Dataset

[**📄 Paper**](https://arxiv.org/pdf/2502.21120),
[**💻 Code**](https://github.com/yunfanLu/SEE)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/SEE?style=social)](https://github.com/yunfanLu/SEE)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE TPAMI</div><img src='images/14-evlight++.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Low-Light Video Enhancement with an Event Camera: A Large-Scale Real-World Dataset, Novel Method, and More
Kanghao Chen\*, Guoqiang Liang\*, <span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu*</span>, Hangyu Li, Lin Wang

**Key Words:** Low-light Video Enhancement, Large-scale Dataset

[**📄 Paper**](https://ieeexplore.ieee.org/document/11192751),
[**💻 Code**](https://github.com/EthanLiang99/EvLight)
[![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2025</div><img src='images/0-iclr25-rgbe-isp.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## RGB-Event ISP: The Dataset and Benchmark
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Yanlin Qian, Ziyang Rao, Junren Xiao, Liming Chen, Hui Xiong

**Key Words:** Event Camera, Image Signal Processor, Color Correction, Denoising

[**📄 Paper**](https://arxiv.org/abs/2501.19129), [**💻 Code**](https://github.com/yunfanLu/RGB-Event-ISP) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/RGB-Event-ISP?style=social)](https://github.com/yunfanLu/RGB-Event-ISP)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE TVCG</div><img src='images/11-egrsvfi.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Self-supervised Learning of Event-guided Video Frame Interpolation for Rolling Shutter Frames
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu*</span>, Guoqiang Liang\*, Lin Wang

**Key Words:** Rolling Shutter Correction, Event-guided Video Frame Interpolation

[**📄 Paper**](https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=11021682),[**💻 Code**](https://github.com/yunfanLu/Self-EvRSVFI) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Self-EvRSVFI?style=social)](https://github.com/yunfanLu/Self-EvRSVFI)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2025</div><img src='images/0-cvpr25-hybrid-demosaic.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Binarized Mamba-Transformer for Lightweight Quad Bayer HybridEVS Demosaicing
Shiyang Zhou, Haijin Zeng, <span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Tong Shao, Ke Tang, Yongyong Chen, Jie Liu, Jingyong Su

**Key Words:** Hybrid Camera, Binarized NN, HybridEVS Demosaicing

[**📄 Paper**](https://arxiv.org/abs/2503.16134), [**💻 Code**](https://github.com/Clausy9/BMTNet) [![GitHub stars](https://img.shields.io/github/stars/Clausy9/BMTNet?style=social)](https://github.com/Clausy9/BMTNet)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/0-eccv24-uniinr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## UniINR: Unifying Spatial-Temporal INR for RS Video Correction, Deblur, and Interpolation with an Event Camera
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Guoqiang Liang, Yusheng Wang, Lin Wang, Hui Xiong

**Key Words:** Rolling Shutter Correction, Deblurring, Frame Interpolation

[**📄 Paper**](https://arxiv.org/pdf/2305.15078), [**💻 Code**](https://github.com/yunfanLu/UniINR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/UniINR?style=social)](https://github.com/yunfanLu/UniINR), [**🎥 Video**](https://youtu.be/Zfx9jBkSZmg)
<!-- <strong><span class='show_paper_citations' data='DhtAFkwAAAAJ:ALROH1vI_8AC'></span></strong> -->
</div>
</div>



<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ECCV 2024</div><img src='images/1-eccv24-inr-event.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Revisit Event Generation Model: Self-Supervised Learning of Event-to-Video Reconstruction with Implicit Neural Representations
Zipeng Wang,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Lin Wang

**Key Words:** Implicit Neural Representations, Model-based Event-to-Video Reconstruction

[**📄 Paper**](https://arxiv.org/pdf/2407.18500), [**💻 Code**](https://github.com/wzpscott/EvINR)[![GitHub stars](https://img.shields.io/github/stars/wzpscott/EvINR?style=social)](https://github.com/wzpscott/EvINR)

</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2024 (Oral)</div><img src='images/4-cvpr24-lowlight.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Towards Robust Event-guided Low-Light Image Enhancement: A Large-Scale Real-World Event-Image Dataset and Novel Approach <span style="color: red;"> Oral 🎤</span>
Guoqiang Liang, Kanghao Chen, Hangyu Li,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Lin Wang

**Key Words:** Low-light Enhancement, Real-world dataset

[**📄 Paper**](https://arxiv.org/pdf/2404.00834), [**💻 Code**](https://github.com/EthanLiang99/EvLight) [![GitHub stars](https://img.shields.io/github/stars/EthanLiang99/EvLight?style=social)](https://github.com/EthanLiang99/EvLight)
, **💾 Dataset** [Baidu Pan](https://pan.baidu.com/s/1ad56IgSmCwDhorhwAwFlog?pwd=w7qe),[OneDrive](https://hkustgz-my.sharepoint.com/:f:/g/personal/gliang041_connect_hkust-gz_edu_cn/Ep_8Acz6cd1GjwtmEjAG0w8BkQsBWDjyHf9_56XSLTNLSw)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR W 2024</div><img src='images/3-cvpr24-demosaic.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Event Camera Demosaicing via Swin Transformer and Pixel-focus Loss
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Yijie Xu, Wenzong MA, Weiyu Guo, Hui Xiong

**Key Words:** Event Camera Demosaicing, RAW domain

[**📄 Paper**](https://arxiv.org/pdf/2404.02731), [**📄 MIPI-2024 Workshop Report**](https://arxiv.org/pdf/2405.04867)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2023</div><img src='images/5-cvpr23-egvsr.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Learning Spatial-Temporal Implicit Neural Representations for Event-Guided Video Super-Resolution
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Zipeng Wang, Minjie Liu, Hongjian Wang, Lin Wang

**Key Words:** Video Super-Resolution, Implicit Neural Representations

[**📄 Paper**](https://arxiv.org/pdf/2303.13767), [**💻 Code**](https://github.com/yunfanLu/INR-Event-VSR) [![GitHub stars](https://img.shields.io/github/stars/yunfanLu/INR-Event-VSR?style=social)](https://github.com/yunfanLu/INR-Event-VSR)
, [**💾 Dataset**](https://pan.baidu.com/s/1_J9rNdhEjEsMSLrv5biflg) `pw: cvpr`, [**🎥 Video**](https://youtu.be/ty531p2Me7Q?si=vFSSi1L8ayyIielv)
</div>
</div>


<div class='paper-box'>
  <div class='paper-box-image'><div>
  <div class="badge">ECCV 2022</div>
    <img src='images/6-eccv22-mmp.png' alt="sym" width="100%">
  </div>
  </div>
<div class='paper-box-text' markdown="1">

## Efficient video deblurring guided by motion magnitude
Yusheng Wang,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Ye Gao, Lin Wang, Zhihang Zhong, Yinqiang Zheng, Atsushi Yamashita

**Key Words:** Video Deblurring, Motion Magnitude Prior

[**📄 Paper**](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136790403.pdf),
[**💻 Code**](https://github.com/sollynoay/MMP-RNN) [![GitHub stars](https://img.shields.io/github/stars/sollynoay/MMP-RNN?style=social)](https://github.com/sollynoay/MMP-RNN)
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IEEE T-AI</div><img src='images/12-vmeta-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Vetaverse: Technologies, applications, and visions toward the intersection of metaverse, vehicles, and transportation systems
Pengyuan Zhou, Jinjing Zhu, Yiting Wang,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Zixiang Wei, Haolin Shi, Yuchen Ding, Yu Gao, Qinglong Huang, Yan Shi, Ahmad Alhilal, Lik-Hang Lee, Tristan Braud, Pan Hui

**Key Words:** Vehicular-Metaverse, Intelligent Transportation Systems, Immersive infotainment

[**📄 Paper**](https://arxiv.org/pdf/2210.15109)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Sensor 2021</div><img src='images/7-change.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Three-Dimensional Model of the Moon with Semantic Information of Craters Based on Chang’e Data
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Yifan Hu, Jun Xiao, Lupeng Liu, Long Zhang, Ying Wang

**Key Words:** Chang E Dataset, 3D model of the Moon, Crater Information

[**📄 Paper**](https://www.mdpi.com/1424-8220/21/3/959)
</div>
</div>

</div>


<!--  -->
# 📑 Underviewed Papers

<div class="publication-grid">


<!-- Under View -->
<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/2501-eventvl.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## EventVL: Understand Event Streams via Multimodal Large Language Model
Pengteng Li,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Pinghao Song, Wuyang Li, Huizai Yao, Hui Xiong

**Key Words:** Vision Large Language Model, Event Camera

[**📄 Paper**](https://arxiv.org/pdf/2501.13707)
</div>
</div>


<!-- Under View -->
<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/2505-event-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## From Events to Enhancement: A Survey on Event-Based Imaging Technologies
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Xiaogang Xu, Pengteng Li, Yusheng Wang, Yi Cui, Huizai Yao, Hui Xiong

**Key Words:** Event-based imaging, Survey

[**📄 Paper**](https://arxiv.org/pdf/2505.05488)
</div>
</div>



<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/10-prior-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Priors in Deep Image Restoration and Enhancement: A Survey
<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Yiqi Lin, Hao Wu, Yunhao Luo, Xu Zheng, Hui Xiong, Lin Wang

**Key Words:** Survey, Image Restoration and Enhancement, Priors Analysis

[**📄 Paper**](https://arxiv.org/pdf/2302.08890),
[**📝 Page**](https://github.com/yunfanLu/Awesome-Image-Prior)
[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Awesome-Image-Prior?style=social)](https://github.com/yunfanLu/Awesome-Image-Prior)
</div>
</div>


<div class='paper-box'><div class='paper-box-image'><div><div class="underview">under review</div><img src='images/9-ev-survey.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1">

## Deep learning for event-based vision: A comprehensive survey and benchmarks
Xu Zheng, Yexin Liu,<span style="font-weight: 600; color: #1a237e; text-decoration: underline dotted; text-underline-offset: 4px; background: linear-gradient(to top, #e3f2fd 30%, transparent 30%); padding: 2px 4px; border-radius: 4px;">Yunfan Lu</span>, Tongyan Hua, Tianbo Pan, Weiming Zhang, Dacheng Tao, Lin Wang

**Key Words:** Survey, Event Cameras, Deep Learning, Vision and Robotics

[**📄 Paper**](https://arxiv.org/pdf/2302.08890), [**📝 Page**](https://github.com/yunfanLu/Awesome-Events-Deep-Learning)[![GitHub stars](https://img.shields.io/github/stars/yunfanLu/Awesome-Events-Deep-Learning?style=social)](https://github.com/yunfanLu/Awesome-Events-Deep-Learning)
</div>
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

<!-- <div id="clustrmap-container" style="width: min(360px, 92vw); height: min(360px, 92vw); display: flex; justify-content: center; align-items: center; overflow: visible; position: relative; margin: 1rem auto 0;">
  <script type="text/javascript" id="clstr_globe" src="//clustrmaps.com/globe.js?d=VbX3oPL9Em_6AJ0mfq2WBPf4-08G4ZPapaz7QR7iwaM"></script>
</div> -->
