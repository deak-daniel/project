export function Checkbox({ title, name }: { title: string; name: string }) {
  return (
    <label htmlFor={name} className="flex items-center gap-3 cursor-pointer group">
      <input
        type="checkbox"
        name={name}
        id={name}
        className="appearance-none w-5 h-5 bg-white dark:bg-slate-700 border-2 border-slate-300 dark:border-slate-600 rounded-md checked:bg-blue-500 checked:border-blue-500 transition-all duration-200 hover:border-blue-500 dark:hover:border-blue-400 hover:shadow-sm cursor-pointer relative checked:after:content-['✓'] checked:after:absolute checked:after:inset-0 checked:after:flex checked:after:items-center checked:after:justify-center checked:after:text-white checked:after:text-sm checked:after:font-bold"
      />
      <span className="text-sm font-medium text-slate-700 dark:text-slate-300 group-hover:text-slate-900 dark:group-hover:text-white transition-colors">
        {title}
      </span>
    </label>
  );
}
