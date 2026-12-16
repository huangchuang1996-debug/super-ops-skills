# 亚马逊 Listing 上传报错对照（8 个常见错误码）

> 每条的原文逐字摘自亚马逊卖家大学 / Seller University 公开 PDF，核对日期见各条。处理步骤是对官方资料的中文整理，后台提示和卖家支持的答复优先。

## 8541 · 匹配冲突与商品编码

**官方原文**：如果您的商品編碼（如 UPC、EAN、JAN、ISBN ）與現有 ASIN 的商品編碼相同，則會出現此錯誤。這意味著，您送出的部分資訊與該特定 ASIN 已有的商品資訊（如商品名稱、品牌、顏色和尺寸）不一致。因此，8541錯誤通常也被稱為「單個對應錯誤」。

**一句话**：8541 表示你填的商品编码（UPC、EAN、JAN、ISBN 等）**和一个已有 ASIN 的编码相同**，但你提交的部分信息（商品名称、品牌、颜色、尺寸等）**和这个 ASIN 已有的信息不一致**，亚马逊不知道该信谁，所以没处理。官方资料把它称为「单个对应错误」（single matching error）。先判断你卖的是不是同一件商品，再选处理路径。

**排查要点**：
- 8541 和 8542 有什么不同
- 官方给的两条处理路径
- 官方资料里的案例和要点
- 重新提交前的自查清单
- 在哪里看到 8541

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-28
- 中文详解：https://surinch.com/tools/amazon-listing-error/8541

## 8560 · 匹配冲突与商品编码

**官方原文**：库存模板中存在无效值；库存模板中有未填写的必填字段；商品编码与任何 ASIN 均不匹配；全球贸易项目代码豁免

**一句话**：8560 表示你在 SKU 里提供的商品数据**不满足创建 ASIN 的要求**，所以亚马逊没有为它建立商品页。简中资料列了四种原因：库存模板里有无效值、有未填写的必填字段、商品编码与任何 ASIN 都不匹配、以及全球贸易项目代码（GTIN）豁免相关问题。对应地，先核对编码位数和校验位，再补齐所在品类模板的必填 / 条件必填字段；编码正确但目录里没有这个商品，就补全字段新建 ASIN；没有条码的商品，要先申请 GTIN 豁免。

**排查要点**：
- 官方列出的四种原因，按这个顺序排查
- 「无效值」最常见在编码列：位数、校验位、被吞掉的前导 0
- 没有条码的商品：先申请 GTIN 豁免，再上传
- 8560 和 8541、8572、13013、90057 怎么区分
- 在哪里看到 8560

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（简体中文 PDF，v1.5，© 2026 Amazon）](https://m.media-amazon.com/images/G/28/AS/AGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- [Amazon《Listings Error Code Guide》（英文 PDF，含 GTIN Exemption 申请步骤）](https://m.media-amazon.com/images/G/35/sp-marketing-toolkit/Sellerfacingguides/Amazon_Listings_Error_Code_Guide.pdf)
- [Amazon.sg《Product Listing Error Guide for Sellers》（英文 PDF，Updated as of 25 May 2021）](https://m.media-amazon.com/images/G/65/SG3P/LISTING_GUIDES/Amazon.sg_Product_Listing_Error_Guide_for_Sellers.pdf)
- [GS1：How to calculate a check digit manually](https://www.gs1.org/services/how-calculate-check-digit-manually)
- 核对日期：2026-11-02
- 中文详解：https://surinch.com/tools/amazon-listing-error/8560

## 8572 · 匹配冲突与商品编码

**官方原文**：提供的商品编码（ASIN、UPC、EAN、ISBN 或 JAN）与品牌或商品不匹配

**一句话**：8572 表示你填的商品编码（UPC、EAN、ISBN、ASIN 或 JAN）**和你要上架的品牌或商品对不上**。亚马逊会把条码在 GS1 登记的公司 / 品牌和你填的品牌比对，对不上就拒绝建 ASIN。官方处理办法是换成与商品真正匹配的编码；如果你确认编码是你自己的，就带上 GS1 证书和品牌关系证明联系卖家支持，并注明 Error 8572。官方同时提醒：反复使用不正确的编码可能导致 ASIN 创建权限被暂停或永久移除。

**排查要点**：
- 亚马逊在比对什么：条码登记的品牌 vs 你填的品牌
- 联系卖家支持之前，先自查这三件事
- 确认编码是你的：申诉要准备哪些材料
- 8572 和 8541、8566、8567、8570、8573 怎么区分
- 在哪里看到 8572

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（简体中文 PDF，v1.5，© 2026 Amazon）](https://m.media-amazon.com/images/G/28/AS/AGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- [Amazon.sg《Product Listing Error Guide for Sellers》（英文 PDF，Updated as of 25 May 2021）](https://m.media-amazon.com/images/G/65/SG3P/LISTING_GUIDES/Amazon.sg_Product_Listing_Error_Guide_for_Sellers.pdf)
- 核对日期：2026-11-02
- 中文详解：https://surinch.com/tools/amazon-listing-error/8572

## 5461 · 品牌与 ASIN 建立

**官方原文**：賣家與品牌所有者沒有連結

**一句话**：5461 出现在「新增商品」或「库存文件上传」**新建 ASIN** 时：你填的品牌已在 Amazon Brand Registry 注册，而亚马逊没有把你的账号和这个品牌的所有者关联起来，所以不允许你为它建新 ASIN。先按 ASIN 建立政策确认目录里确实还没有这个商品；没有、且你能证明是品牌正品，再点报错里的链接提交申请，或开 case 联系卖家支持。

**排查要点**：
- 为什么会被拦：品牌注册后，新 ASIN 的建立权限收紧
- 官方给的两条解决方案
- 联系卖家支持前要备好的材料（官方清单）
- 官方资料里的案例：自认是品牌方，仍被以「品类不符」驳回
- 5461 和 5665、8541 怎么区分
- 在哪里看到 5461

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-29
- 中文详解：https://surinch.com/tools/amazon-listing-error/5461

## 5665 · 品牌与 ASIN 建立

**官方原文**：輸入的品牌名稱尚未獲得亞馬遜核准

**一句话**：5665 出现在「新增商品」或「库存文件上传」时：亚马逊认为你在品牌字段里填的品牌名称是**新的、还没被核准**。没有品牌的商品，品牌字段改填「Generic」；有自己的品牌，就点报错里的链接，提交品牌名称、商品或包装上**永久性品牌标志的实拍图**（用库存文件的还要给处理报告批次编号），或者按英文资料的办法先做品牌注册（Brand Registry）/ 开 case。

**排查要点**：
- 亚马逊怎么定义「品牌」，以及什么时候该填 Generic
- 点报错链接后要提交的 3 项信息
- 实拍图的 4 条标准（最常被卡的一步）
- 官方资料里的案例：图片被判「不是真实图片」
- 5665 和 5461 怎么区分
- 在哪里看到 5665

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-29
- 中文详解：https://surinch.com/tools/amazon-listing-error/5665

## 8007 · 变体（父子）关系

**官方原文**：引用的父 SKU 未被正確設定為父商品

**一句话**：8007 出现在用库存文件建立**变体（父子）关系**时：子商品那一行的「父 SKU」指向的 SKU，在亚马逊那边**不是一个设置成功的父商品**——可能写错了 SKU，可能建它时没标成「父」，也可能它自己就因为别的错误没建成功。所以先去查那个父 SKU，而不是子 SKU。

**排查要点**：
- 官方列的 4 个原因
- 官方给的 4 步处理（用库存文件重新提交）
- 8007 和相邻的变体报错怎么区分
- 为什么常被搜成「批量表格报错 8007」
- 在哪里看到 8007

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-28
- 中文详解：https://surinch.com/tools/amazon-listing-error/8007

## 90057 · 参数与系统

**官方原文**：您的匯入檔案中有一列包含無效值

**一句话**：90057 只出现在**库存文件（表格）上传**里：某个字段填的值不在亚马逊为这个字段预设的有效值集合中，这一行就不会被处理。按官方步骤，下载上传后的模板，在「上传数据处理一览」里找到被橘色标出的参数，换成下拉菜单里的有效值（或「Data Definitions / 数据定义」表里列的值），再重新提交。模板要从你要上传的那个站点下载。

**排查要点**：
- 官方四步：在处理后的模板里找橘色标记
- 「有效值」从哪里查：下拉菜单、Data Definitions 和同站点模板
- 90057 和 90054、90056、90111、90114、99010 怎么区分
- 重新提交前看一眼「新增-删除」列：x 和 d 的区别
- 在哪里看到 90057

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-31
- 中文详解：https://surinch.com/tools/amazon-listing-error/90057

## 13013 · 参数与系统

**官方原文**：亞馬遜目錄中並沒有您提供的 SKU，因此無法對此 SKU 進行任何操作

**一句话**：13013 表示你提交的价格、库存或商品数据所针对的 SKU **不在亚马逊目录里**，所以这条数据没有被处理。官方给的常见原因有两个：这个 SKU 从来没有成功添加，或者已经被删除。如果是用库存文件新建商品时出现，先修掉同一个 SKU 的其他报错再重传；如果是刚删除又想重建，要等删除满 24 小时。

**排查要点**：
- 官方列出的两个常见原因
- 新建商品时报 13013：多半是同一个 SKU 还有别的错误
- 删除后马上重建：要等 24 小时
- 13013 和 13006、13008、13043、90057 怎么区分
- 在哪里看到 13013

**出处**：
- [亚马逊全球开店·卖家大学《上传商品 Listing 基础学习资料：Listing 上传常见错误类型》（繁体中文 PDF，v1.5，© 2024 Amazon）](https://m.media-amazon.com/images/G/28/TWGS/SU/CN_GS_Listing_Basics_1.5_Listing_Error_Code_TW.pdf)
- [Amazon Seller University《Listing Troubleshooting: How to Resolve Listing Errors》（英文 PDF）](https://m.media-amazon.com/images/G/02/selleruniversity/Listings_Troubleshooting_EN4.pdf)
- 核对日期：2026-10-31
- 中文详解：https://surinch.com/tools/amazon-listing-error/13013
