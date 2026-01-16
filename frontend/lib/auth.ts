import { createAuth } from "better-auth";
import { drizzleAdapter } from "better-auth/adapters/drizzle";
import { getDb } from "@/lib/db";
import { github, google } from "better-auth/providers";
import { user, session, account } from "@/lib/db/schema";

export const auth = createAuth({
  database: drizzleAdapter(getDb(), {
    provider: "pg",
    tables: {
      user,
      session,
      account,
    },
  }),
  providers: [
    github({
      clientId: process.env.GITHUB_CLIENT_ID || "",
      clientSecret: process.env.GITHUB_CLIENT_SECRET || "",
    }),
    google({
      clientId: process.env.GOOGLE_CLIENT_ID || "",
      clientSecret: process.env.GOOGLE_CLIENT_SECRET || "",
    }),
  ],
  baseURL: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3001",
  secret: process.env.AUTH_SECRET || process.env.BETTER_AUTH_SECRET || "your-secret-key-change-in-production",
});
