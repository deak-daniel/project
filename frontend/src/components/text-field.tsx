export function TextField({
  title,
  name,
  placeholder,
  fieldType = 'text',
}: {
  title: string;
  name: string;
  placeholder: string;
  fieldType?: 'number' | 'text';
}) {
  return (
    <div className="flex flex-col gap-2">
      <label
        htmlFor={name}
        className="text-sm font-medium text-slate-700 dark:text-slate-300"
      >
        {title}
      </label>
      <input
        required
        type={fieldType}
        name={name}
        id={name}
        placeholder={placeholder}
        className="px-4 py-2 bg-white dark:bg-slate-700 border border-slate-300 dark:border-slate-600 rounded-lg text-slate-900 dark:text-white placeholder-slate-400 dark:placeholder-slate-500 focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all duration-200 hover:border-slate-400 dark:hover:border-slate-500"
      />
    </div>
  );
}
