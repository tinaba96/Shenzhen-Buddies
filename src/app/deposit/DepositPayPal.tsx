'use client'

import { PayPalButtons, PayPalScriptProvider } from '@paypal/react-paypal-js'
import { useRouter } from 'next/navigation'
import { useRef, useState } from 'react'

const START_FAILED =
  'PayPal did not open. Nothing was charged. Please try again, or pay by card.'
// The payment may have gone through when only the reply was lost, so this does
// not tell anyone to simply pay again.
const CONFIRM_FAILED =
  'We could not confirm your PayPal payment. Please check your PayPal account and message us before trying again.'

// The PayPal button on /deposit. It sits inside the deposit form and uses the
// same fields: PayPal only opens once the form is valid, both boxes included.
// The server checks everything again before it creates the order.
export function DepositPayPal({ clientId }: { clientId: string }) {
  const router = useRouter()
  const root = useRef<HTMLDivElement>(null)
  const [error, setError] = useState<string | null>(null)
  const [capturing, setCapturing] = useState(false)
  const form = () => root.current?.closest('form') ?? null

  return (
    <div ref={root}>
      {error && (
        <p role="alert" className="mb-3 text-sm text-rose-700 dark:text-rose-300">
          {error}
        </p>
      )}
      {capturing && (
        <p role="status" className="mb-3 text-sm text-zinc-500">
          Confirming your payment…
        </p>
      )}
      <PayPalScriptProvider options={{ clientId, currency: 'USD', intent: 'capture' }}>
        <PayPalButtons
          // PayPal only: cards already have their own button, through Stripe.
          fundingSource="paypal"
          disabled={capturing}
          style={{ shape: 'pill', label: 'paypal', height: 48 }}
          onClick={(_data, actions) => {
            setError(null)
            return form()?.reportValidity() ? actions.resolve() : actions.reject()
          }}
          createOrder={async () => {
            const el = form()
            const res = await fetch('/api/paypal/create-deposit', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify(el ? Object.fromEntries(new FormData(el)) : {}),
            })
            const data = (await res.json().catch(() => ({}))) as {
              orderId?: string
              error?: string
            }
            if (!res.ok || !data.orderId) {
              throw new Error(data.error ?? 'Could not start PayPal payment')
            }
            return data.orderId
          }}
          onApprove={async (data) => {
            setCapturing(true)
            try {
              const res = await fetch('/api/paypal/capture-deposit', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ orderId: data.orderID }),
              })
              if (!res.ok) {
                setError(CONFIRM_FAILED)
                return
              }
              router.push('/deposit?paid=1')
            } catch {
              setError(CONFIRM_FAILED)
            } finally {
              setCapturing(false)
            }
          }}
          onError={() => setError(START_FAILED)}
        />
      </PayPalScriptProvider>
    </div>
  )
}
