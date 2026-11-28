import { useEffect, useState } from "react";
import "./TitleScreen.css";

interface Props {
  onStartAlm: () => void;
  onStartCelica: () => void;
  onContinue: () => void;
  /** Jump to post-clear ending (dual-route verification). */
  onViewEnding?: () => void;
  hasSave: boolean;
  onWipe: () => void;
}

export function TitleScreen({
  onStartAlm,
  onStartCelica,
  onContinue,
  onViewEnding,
  hasSave,
  onWipe,
}: Props) {
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const t = requestAnimationFrame(() => setReady(true));
    return () => cancelAnimationFrame(t);
  }, []);

  return (
    <section className={`title ${ready ? "title--in" : ""}`}>
      <div className="title__atmosphere" aria-hidden>
        <div className="title__sun" />
        <div className="title__ridge title__ridge--back" />
        <div className="title__ridge title__ridge--mid" />
        <div className="title__ridge title__ridge--fore" />
        <div className="title__grain" />
      </div>

      <div className="title__content">
        <p className="title__brand">FIRE EMBLEM</p>
        <h1 className="title__headline">外　伝</h1>
        <p className="title__lede">
          瓦伦西亚大陆。先走阿尔姆军（拉姆村），再用指令切换赛莉卡军——与原作外传一样分进合击。
        </p>
        <div className="title__actions">
          <button type="button" className="title__cta" onClick={onStartAlm}>
            ▶ 开始（阿尔姆）
          </button>
          <button type="button" className="title__cta title__cta--ghost" onClick={onStartCelica}>
            ▶ 赛莉卡篇
          </button>
          {hasSave && (
            <button type="button" className="battle__btn" onClick={onContinue}>
              继续旅程
            </button>
          )}
          {onViewEnding && (
            <button type="button" className="battle__btn" onClick={onViewEnding}>
              终章观摩（双线通关）
            </button>
          )}
          {hasSave && (
            <button type="button" className="battle__btn" onClick={onWipe}>
              清除存档
            </button>
          )}
        </div>
      </div>
    </section>
  );
}
