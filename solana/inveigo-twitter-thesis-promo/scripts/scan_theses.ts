// Scan all open (Active) Inveigo theses + their titles from the evidence daemon.
// Run from ~/projects/Accord/inveigo/apps/cli (needs @inveigo/sdk resolution):
//   INVEIGO_RPC_URL=https://api.mainnet-beta.solana.com bun <this-file>.ts
// Emits one JSON per line: {address, title, pot, seed, expiresAt, mint}
import { createSolanaRpc } from "@solana/kit";
import { fetchItemsByState, type ScannedItem } from "@inveigo/sdk";

const rpcUrl = process.env.INVEIGO_RPC_URL!;
const daemon = rpcUrl.includes("devnet")
  ? "https://api.devnet.useaccord.xyz"
  : "https://api.useaccord.xyz";

const toHex = (m: Record<string, number>) =>
  Object.values(m).map((b) => b.toString(16).padStart(2, "0")).join("");

async function main() {
  const rpc = createSolanaRpc(rpcUrl);
  const items = (await fetchItemsByState(rpc, [0])) as ScannedItem[];
  for (const it of items) {
    const hash = toHex(it.data.claimHash as unknown as Record<string, number>);
    let title = "";
    try {
      const res = await fetch(`${daemon}/domains/${hash}`);
      if (res.ok) {
        const text = await res.text();
        for (const line of text.split("\n")) {
          if (line.startsWith("title:")) {
            title = line.split(":", 2)[1].trim();
            break;
          }
        }
      }
    } catch {
      // daemon unreachable: emit without title; queries.json needs it — fix env first
    }
    console.log(
      JSON.stringify({
        address: it.address,
        title,
        pot: it.data.pot.toString(),
        seed: it.data.seed.toString(),
        expiresAt: it.data.expiresAt.toString(),
        mint: it.data.mint,
      }),
    );
  }
}
main();
