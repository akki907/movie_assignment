import type { LucideIcon } from "lucide-react";
import type { ReactNode } from "react";

import { Card, CardContent, CardHeader } from "@/components/ui/card";

export function EmptyState({
  icon: Icon,
  title,
  message,
  action,
}: {
  icon: LucideIcon;
  title: string;
  message: string;
  action?: ReactNode;
}) {
  return (
    <Card className="mx-auto max-w-md border-dashed">
      <CardHeader className="flex flex-col items-center text-center">
        <Icon className="mb-2 h-12 w-12 text-muted-foreground" />
        <h2 className="text-lg font-semibold">{title}</h2>
      </CardHeader>
      <CardContent className="flex flex-col items-center gap-4 text-center text-sm text-muted-foreground">
        <p>{message}</p>
        {action}
      </CardContent>
    </Card>
  );
}
