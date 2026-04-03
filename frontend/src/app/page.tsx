export default function Home() {
  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center">
      <div className="max-w-md mx-auto bg-white rounded-xl shadow-md overflow-hidden">
        <div className="p-8">
          <div className="uppercase tracking-wide text-sm text-indigo-500 font-semibold">
            Bazaar@IITGN
          </div>
          <h1 className="block mt-1 text-lg leading-tight font-medium text-black">
            The Community Exchange
          </h1>
          <p className="mt-2 text-gray-500">
            Welcome to the official peer-to-peer marketplace for IITGN community.
            Buy, sell, and trade items with ease.
          </p>
          <p className="mt-4 text-sm text-gray-400">
            Checkpoint 1: Basic Frontend and Backend Setup
          </p>
        </div>
      </div>
    </div>
  );
}
