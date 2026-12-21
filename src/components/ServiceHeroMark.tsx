// The hero for a service with no fitting photograph: dark field, warm glow
// and the service's Chinese characters set large and faint. Used by
// /services and /services/[slug].
export function ServiceHeroMark({ mark }: { mark: string }) {
  return (
    <div aria-hidden className="absolute inset-0 overflow-hidden">
      <div
        className="absolute inset-0"
        style={{
          backgroundImage:
            'radial-gradient(ellipse at 80% 20%, rgba(251,191,36,0.28), transparent 55%), radial-gradient(ellipse at 10% 90%, rgba(244,63,94,0.25), transparent 60%)',
        }}
      />
      <span
        lang="zh-Hans"
        className="absolute -bottom-10 right-0 select-none text-[10rem] font-bold leading-none text-white/[0.06] sm:text-[16rem]"
      >
        {mark}
      </span>
    </div>
  )
}
