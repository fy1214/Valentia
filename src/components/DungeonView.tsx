import { useEffect, useMemo, useState } from "react";
import type { DungeonDef, DungeonRoom } from "../data/dungeons";
import type { CampaignProgress } from "../data/types";
import {
  addGold,
  dungeonClearedRooms,
  goldFor,
  markDungeonRoom,
  setDungeonRoomAt,
} from "../engine/progress";
import { playSfx, startBgm, stopBgm, unlockAudio } from "../engine/sfx";
import "./DungeonView.css";

interface Props {
  dungeon: DungeonDef;
  progress: CampaignProgress;
  onProgress: (p: CampaignProgress) => void;
  onEnterBoss: (chapterId: string, nodeId: string, roomId: string) => void;
  onLeave: () => void;
}

export function DungeonView({
  dungeon,
  progress,
  onProgress,
  onEnterBoss,
  onLeave,
}: Props) {
  useEffect(() => {
    startBgm("dungeon");
    return () => stopBgm();
  }, []);

  const cleared = useMemo(
    () => new Set(dungeonClearedRooms(progress, dungeon.id)),
    [progress, dungeon.id],
  );
  const startId =
    progress.dungeonRoomAt?.[dungeon.id] &&
    dungeon.rooms[progress.dungeonRoomAt[dungeon.id]!]
      ? progress.dungeonRoomAt[dungeon.id]!
      : dungeon.startRoom;
  const [roomId, setRoomId] = useState(startId);
  const [flash, setFlash] = useState<string | null>(null);

  const room = dungeon.rooms[roomId]!;
  const gold = goldFor(progress);

  const blockedBoss = (destId: string) => {
    const dest = dungeon.rooms[destId];
    if (!dest || dest.kind !== "boss") return false;
    const pending = Object.values(dungeon.rooms).filter(
      (r) => r.kind === "battle" && r.chapterId && !cleared.has(r.id),
    );
    return pending.length > 0;
  };

  const go = (nextId: string) => {
    if (blockedBoss(nextId)) {
      setFlash("先肃清沿途的敌群房间。");
      playSfx("select");
      return;
    }
    unlockAudio();
    playSfx("select");
    setFlash(null);
    setRoomId(nextId);
    onProgress(setDungeonRoomAt(progress, dungeon.id, nextId));
  };

  const claimRoom = (r: DungeonRoom) => {
    unlockAudio();
    if (cleared.has(r.id)) {
      setFlash("这里已经搜过了。");
      return;
    }
    let next = markDungeonRoom(progress, dungeon.id, r.id);
    const bits: string[] = [];
    if (r.gold) {
      next = addGold(next, r.gold);
      bits.push(`获得 ${r.gold} 金币`);
    }
    if (r.heal) {
      // Battles spawn from roster at full HP; spring is a Gaiden-style rest beat.
      bits.push("全军休整完毕，下一战满血出击");
    }
    playSfx(r.gold || r.heal ? "ok" : "select");
    onProgress(next);
    setFlash(bits.length ? bits.join(" · ") : "记录了这间房间。");
  };

  const enterBoss = () => {
    if (!room.chapterId) return;
    unlockAudio();
    playSfx("ok");
    onProgress(setDungeonRoomAt(progress, dungeon.id, room.id));
    onEnterBoss(room.chapterId, dungeon.id, room.id);
  };

  return (
    <div className="dung">
      <header className="dung__top">
        <div>
          <p className="dung__brand">VALENTIA · DUNGEON</p>
          <h1 className="dung__title">{dungeon.title}</h1>
          <p className="dung__lede">{dungeon.blurb}</p>
        </div>
        <div className="dung__meta">
          <span>金币 {gold}</span>
          <button type="button" className="dung__ghost" onClick={onLeave}>
            退出神殿
          </button>
        </div>
      </header>

      <div className="dung__stage" role="application" aria-label={dungeon.title}>
        <div className="dung__floor" />
        {Object.values(dungeon.rooms).map((r) => {
          const here = r.id === roomId;
          const done = cleared.has(r.id);
          return (
            <button
              key={r.id}
              type="button"
              className={[
                "dung__node",
                `dung__node--${r.kind}`,
                here ? "is-here" : "",
                done ? "is-cleared" : "",
              ]
                .filter(Boolean)
                .join(" ")}
              style={{ left: `${r.x}%`, top: `${r.y}%` }}
              onClick={() => {
                if (room.exits.includes(r.id) || r.id === roomId) go(r.id);
                else setFlash("需先经过相连的房间。");
              }}
              title={r.title}
            >
              <span className="dung__glyph" aria-hidden>
                {glyph(r.kind)}
              </span>
              <span className="dung__label">{r.title}</span>
            </button>
          );
        })}
        <div
          className="dung__party"
          style={{ left: `${room.x}%`, top: `${room.y}%` }}
          aria-hidden
        />
      </div>

      <aside className="dung__panel">
        <h2>{room.title}</h2>
        <p>{room.blurb}</p>
        {flash && <p className="dung__flash">{flash}</p>}
        <div className="dung__actions">
          {(room.kind === "treasure" || room.kind === "spring") && (
            <button
              type="button"
              className="dung__btn"
              disabled={cleared.has(room.id)}
              onClick={() => claimRoom(room)}
            >
              {cleared.has(room.id)
                ? "已搜刮"
                : room.kind === "spring"
                  ? "饮用圣泉"
                  : "搜刮宝藏"}
            </button>
          )}
          {(room.kind === "boss" || room.kind === "battle") && room.chapterId && (
            <button
              type="button"
              className="dung__btn dung__btn--fight"
              disabled={cleared.has(room.id)}
              onClick={enterBoss}
            >
              {cleared.has(room.id)
                ? "已肃清"
                : room.kind === "boss"
                  ? "进入决战"
                  : "肃清房间"}
            </button>
          )}
          <div className="dung__exits">
            {room.exits.map((ex) => {
              const dest = dungeon.rooms[ex];
              if (!dest) return null;
              return (
                <button key={ex} type="button" className="dung__exit" onClick={() => go(ex)}>
                  → {dest.title}
                </button>
              );
            })}
          </div>
        </div>
      </aside>
    </div>
  );
}

function glyph(kind: DungeonRoom["kind"]): string {
  switch (kind) {
    case "entrance":
      return "门";
    case "treasure":
      return "宝";
    case "spring":
      return "泉";
    case "boss":
      return "敌";
    case "battle":
      return "战";
    default:
      return "廊";
  }
}
