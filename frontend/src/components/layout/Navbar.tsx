import { Film, Heart, Home, Moon, Sun } from "lucide-react";
import { useTheme } from "next-themes";
import { Link, useLocation } from "react-router-dom";

import { Button } from "@/components/ui/button";

export function Navbar() {
  const { theme, setTheme } = useTheme();
  const location = useLocation();

  const linkClass = (path: string) =>
    location.pathname === path ? "bg-accent" : "";

  return (
    <header className="sticky top-0 z-50 w-full border-b border-border/40 bg-background/80 backdrop-blur-sm">
      <div className="mx-auto flex h-14 max-w-7xl items-center justify-between px-4">
        <Link to="/" className="flex items-center gap-2 font-semibold">
          <Film className="h-6 w-6" />
          <span>MovieExplorer</span>
        </Link>
        <nav className="flex items-center gap-1">
          <Button variant="ghost" asChild className={linkClass("/")}>
            <Link to="/">
              <Home className="mr-1 h-4 w-4" />
              Home
            </Link>
          </Button>
          <Button variant="ghost" asChild className={linkClass("/genres")}>
            <Link to="/genres">Genres</Link>
          </Button>
          <Button variant="ghost" asChild className={linkClass("/favorites")}>
            <Link to="/favorites">
              <Heart className="mr-1 h-4 w-4" />
              Favorites
            </Link>
          </Button>
          <Button
            type="button"
            variant="ghost"
            size="icon"
            aria-label="Toggle theme"
            onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
          >
            <Sun className="h-5 w-5 dark:hidden" />
            <Moon className="hidden h-5 w-5 dark:inline" />
          </Button>
        </nav>
      </div>
    </header>
  );
}
