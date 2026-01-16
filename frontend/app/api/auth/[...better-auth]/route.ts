import { auth } from "@/lib/auth";
import { NextRequest } from "next/server";

export const { GET, POST } = auth.handlers;
