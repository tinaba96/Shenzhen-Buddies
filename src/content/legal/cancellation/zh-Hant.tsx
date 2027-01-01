import Link from 'next/link'

import { MailLink, accentLinkClass, linkClass } from '../shared'
import type { CancellationCopy } from '.'

export const cancellationZhHant: CancellationCopy = {
  seo: {
    title: '取消及退款政策 — Shenzhen Buddies',
    description:
      'Shenzhen Buddies 行程的取消及退款安排：US$5 訂金何時退還，以及透過網站結賬付款的行程如何退款。',
  },
  title: <>取消及退款政策</>,
  effective: (date) => <>生效日期：{date}</>,
  lead: (
    <>
      計劃總會有變。取消嚮導預約後可以取回多少，我們在這裏以淺白文字說清楚。US$5 訂金，以及你直接付給我們或嚮導的行程費用，適用第 9 節。下表及第 1–4 節適用於透過本網站結賬付款的行程。
    </>
  ),
  table: { when: <>取消時間</>, refund: <>退款</> },
  rows: {
    beforeConfirm: {
      when: '我們確認預約之前',
      refund: '100%——全數退款',
    },
    over72: {
      when: '行程開始前 72 小時或以上',
      refund: '100%——全數退款',
    },
    between: {
      when: '開始前 72 至 24 小時之間',
      refund: '90%（取消手續費 10%）',
    },
    under24: {
      when: '開始前不足 24 小時',
      refund: '20%（取消手續費 80%）',
    },
    declined: {
      when: '我們未能確認／婉拒預約',
      refund: '100%——全數退款',
    },
  },
  sections: [
    {
      title: '1. 預約確認之前',
      body: (
        <p>
          你預約並付款後，我們會為你預留這一天；在我們的團隊（或你的嚮導）審核申請期間，款項會暫時保留。在預約
          <strong>確認</strong>之前，你可隨時取消，並獲
          <strong>全數退款</strong>。
        </p>
      ),
    },
    {
      title: '2. 預約確認之後',
      body: (
        <>
          <p>
            預約確認後，以下分級安排適用，時間由
            <strong>行程的預定開始時間</strong>（深圳時間，UTC+8）起計：
          </p>
          <ul className="ml-5 list-disc space-y-1">
            <li>
              <strong>開始前 72 小時或以上：</strong>全數退款（100%）。
            </li>
            <li>
              <strong>開始前 72 至 24 小時之間：</strong>退款 90%，並收取 10%
              取消手續費。
            </li>
            <li>
              <strong>開始前不足 24 小時：</strong>退款 20%，並收取 80%
              取消手續費。
            </li>
          </ul>
          <p>
            在你確認取消之前，取消按鈕上會顯示確實的退款金額，讓你清楚知道可以取回多少。
          </p>
        </>
      ),
    },
    {
      title: '3. 如我們未能確認你的預約',
      body: (
        <p>
          如我們或你的嚮導未能確認你申請的日子，預約會被婉拒，你會自動獲得
          <strong>全數退款</strong>，毋須採取任何行動。
        </p>
      ),
    },
    {
      title: '4. 未有到場',
      body: (
        <p>
          如你沒有預先取消，亦沒有在約定的時間及地點到場，該預約將當作
          <strong>開始前不足 24 小時</strong>取消處理（
          <strong>退款 20%</strong>）。
        </p>
      ),
    },
    {
      title: '5. 退款方式',
      body: (
        <p>
          退款會經你付款時使用的 Stripe 或 PayPal
          退回你原本的付款方式。視乎你的銀行或發卡機構，退款一般需時{' '}
          <strong>5–10 個工作天</strong>
          才會在你的結單上顯示。退款金額按你實際支付的金額（扣除優惠碼折扣後）計算。
        </p>
      ),
    },
    {
      title: '6. 如何取消',
      body: (
        <p>
          登入後前往
          <Link href="/guide" className={accentLinkClass}>
            預約頁面
          </Link>
          ，在「我的預約」下找到該預約，然後選擇<strong>取消</strong>
          。在你確認之前，按鈕上會顯示根據本政策適用的退款金額。
        </p>
      ),
    },
    {
      title: '7. 更改日期',
      body: (
        <p>
          目前未能在應用程式內更改已確認預約的日期或時間。如需改期，請先取消預約（按本政策處理），再預約新的日子，或電郵至{' '}
          <MailLink />
          ，我們會盡力協助。
        </p>
      ),
    },
    {
      title: '8. 貨幣及價格',
      body: (
        <p>
          試營運期間，大部分行程免費。收費的行程會在頁面上以美元列明價格，付款方式由你與我們或嚮導商定。如行程透過網站結賬付款，預約及退款均以加拿大元（CAD）處理，並按結賬時顯示的劃一每小時收費計算。你的發卡機構或會收取其本身的貨幣兌換費用或其他費用，這並非我們所能控制。
        </p>
      ),
    },
    {
      title: '9. 訂金及直接支付的行程費用',
      body: (
        <>
          <p>
            每個行程收取 US$5 預約訂金。行程商定後，我們或嚮導會把付款連結傳給你。上文第 1–4、6、8 節不適用於訂金，訂金按以下規則處理：
          </p>
          <ul className="ml-5 list-disc space-y-1">
            <li>
              行程完成後：<strong>全數退款</strong>；
            </li>
            <li>
              我們未能確認你選的日子，或我們或嚮導取消行程：<strong>全數退款</strong>；
            </li>
            <li>
              日子確認之前你取消：<strong>全數退款</strong>；
            </li>
            <li>
              日子確認之後，你在約定開始時間（深圳時間，UTC+8）前 48 小時或以上取消：<strong>全數退款</strong>；
            </li>
            <li>
              日子確認之後，你在開始前不足 48 小時取消，或沒有到場：<strong>不設退款</strong>。
            </li>
          </ul>
          <p>
            如你已將行程費用直接付給我們或嚮導，行程取消時能否退款，同樣按以上規則處理。行程完成後，只會退還訂金。
          </p>
          <p>
            你亦可與嚮導在聊天中商定對你更寬鬆的安排。
          </p>
          <p>
            訂金的收取及退款均以付款頁面顯示的貨幣為準。如需取消，以帳號預約的，可在預約列表中選擇「取消」；亦可電郵至 <MailLink />
            ，或透過你安排行程時所用的聯絡方式通知我們。
          </p>
        </>
      ),
    },
    {
      title: '10. 查詢',
      body: (
        <p>
          如你覺得取消或退款有任何不妥，請電郵至 <MailLink />
          ，我們會跟進。
        </p>
      ),
    },
  ],
  footer: (
    <>
      本取消及退款政策構成我們
      <Link href="/terms" className={linkClass}>
        服務條款
      </Link>
      的一部分，並應與之一併閱讀。由 Tensai Tech Inc. 營運。
    </>
  ),
}
